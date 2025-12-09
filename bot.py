#!/usr/bin/env python3
"""
Option Pricing Bot - SIMPLEST WORKING VERSION
"""

import logging
import numpy as np
from scipy.stats import norm
import yfinance as yf
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ConversationHandler

# --- Load token from .env ---
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Setup
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# States
TYPE, PARAMS = range(2)
user_data = {}

# Black-Scholes
def black_scholes(S, K, T, r, sigma, option_type="call"):
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    
    if option_type == "call":
        price = S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)
        delta = norm.cdf(d1)
    else:
        price = K*np.exp(-r*T)*norm.cdf(-d2) - S*norm.cdf(-d1)
        delta = -norm.cdf(-d1)
    
    gamma = norm.pdf(d1) / (S*sigma*np.sqrt(T))
    vega = S*norm.pdf(d1)*np.sqrt(T)*0.01
    
    return price, delta, gamma, vega

# Binomial tree
def binomial_tree(S, K, T, r, sigma, option_type="call", n=50):
    dt = T/n
    u = np.exp(sigma*np.sqrt(dt))
    d = 1/u
    p = (np.exp(r*dt) - d)/(u - d)
    
    asset = np.zeros((n+1, n+1))
    option = np.zeros((n+1, n+1))
    
    for i in range(n+1):
        for j in range(i+1):
            asset[j,i] = S*(u**(i-j))*(d**j)
    
    for j in range(n+1):
        if option_type == "call":
            option[j,n] = max(asset[j,n] - K, 0)
        else:
            option[j,n] = max(K - asset[j,n], 0)
    
    for i in range(n-1, -1, -1):
        for j in range(i+1):
            hold = np.exp(-r*dt)*(p*option[j,i+1] + (1-p)*option[j+1,i+1])
            option[j,i] = hold
    
    price = option[0,0]
    
    if n >= 1:
        delta = (option[0,1] - option[1,1])/(asset[0,1] - asset[1,1])
    else:
        delta = 0.0
    
    return price, delta

# Bot commands
async def start(update: Update, context):
    await update.message.reply_text(
        "🤖 *Option Pricing Bot*\n"
        "Commands:\n"
        "/price - Price option\n"
        "/test - Run tests\n"
        "/live AAPL - Stock price\n"
        "/help - Instructions",
        parse_mode='Markdown'
    )

async def help_command(update: Update, context):
    await update.message.reply_text(
        "📖 Help\n"
        "1. /price - Price option\n"
        "2. Choose Call/Put\n"
        "3. Enter: S K T r σ\n"
        "Example: 100 100 1 0.05 0.2",
        parse_mode='Markdown'
    )

async def live_price(update: Update, context):
    if not context.args:
        await update.message.reply_text("Usage: /live AAPL")
        return
    
    ticker = context.args[0].upper()
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1d")
        price = hist['Close'].iloc[-1]
        await update.message.reply_text(f"📊 {ticker}: ${price:.2f}")
    except:
        await update.message.reply_text(f"❌ Error: {ticker}")

async def test_command(update: Update, context):
    await update.message.reply_text("🧪 Testing...")

    call_price, delta, gamma, vega = black_scholes(100, 100, 1, 0.05, 0.2, "call")
    put_price, _, _, _ = black_scholes(100, 100, 1, 0.05, 0.2, "put")
    bin_price, bin_delta = binomial_tree(100, 100, 1, 0.05, 0.2, "call", 50)
    
    await update.message.reply_text(
        f"✅ *Test Results*\n"
        f"BS Call: ${call_price:.4f}\n"
        f"BS Put: ${put_price:.4f}\n"
        f"Binomial: ${bin_price:.4f}\n"
        f"Delta: {delta:.4f}",
        parse_mode='Markdown'
    )

async def price_option(update: Update, context):
    keyboard = [[InlineKeyboardButton("Call", callback_data='call'),
                 InlineKeyboardButton("Put", callback_data='put')]]
    await update.message.reply_text("Choose:", reply_markup=InlineKeyboardMarkup(keyboard))
    return TYPE

async def option_handler(update: Update, context):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    user_data[user_id] = {'type': query.data}
    
    await query.edit_message_text(f"✅ {query.data.upper()}\nEnter: S K T r σ\nExample: 100 100 1 0.05 0.2")
    return PARAMS

async def params_handler(update: Update, context):
    user_id = update.message.from_user.id
    
    try:
        values = update.message.text.strip().split()
        if len(values) != 5:
            raise ValueError("Need 5 values")
        
        S, K, T, r, sigma = map(float, values)
        option_type = user_data[user_id]['type']
        
        bs_price, delta, gamma, vega = black_scholes(S, K, T, r, sigma, option_type)
        bin_price, bin_delta = binomial_tree(S, K, T, r, sigma, option_type, 50)
        
        result = (
            f"📊 *{option_type.upper()} OPTION*\n"
            f"Black-Scholes: ${bs_price:.4f}\n"
            f"Binomial: ${bin_price:.4f}\n"
            f"Delta: {delta:.4f}\n"
            f"Gamma: {gamma:.6f}\n"
            f"Vega: ${vega:.2f}"
        )
        
        await update.message.reply_text(result, parse_mode='Markdown')
        
        if user_id in user_data:
            del user_data[user_id]
            
    except Exception as e:
        await update.message.reply_text(f"❌ Error: {str(e)[:50]}\nTry: 100 100 1 0.05 0.2")
        return PARAMS
    
    return ConversationHandler.END

async def cancel(update: Update, context):
    user_id = update.message.from_user.id
    if user_id in user_data:
        del user_data[user_id]
    await update.message.reply_text("❌ Cancelled")
    return ConversationHandler.END

# Main
def main():
    print("="*50)
    print("🤖 OPTION PRICING BOT STARTING")
    print("="*50)
    
    app = Application.builder().token(TOKEN).build()
    
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('price', price_option)],
        states={
            TYPE: [CallbackQueryHandler(option_handler)],
            PARAMS: [MessageHandler(filters.TEXT & ~filters.COMMAND, params_handler)],
        },
        fallbacks=[CommandHandler('cancel', cancel)]
    )
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("live", live_price))
    app.add_handler(CommandHandler("test", test_command))
    app.add_handler(conv_handler)
    
    print(f"Bot: @HeletiBot")
    print("✅ Bot running...")
    print("="*50)
    
    app.run_polling()

if __name__ == '__main__':
    main()
