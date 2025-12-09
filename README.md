Option Pricing Telegram Bot 🤖📈
📋 Project Overview
A fully-featured Telegram bot for pricing European and American options, implementing both Black-Scholes-Merton and Cox-Ross-Rubinstein binomial tree models. This project serves as the submission for Home Assignment 4 in Big Data Analytics.

Author: Heleti Edwin
Submission Date: December 2025

✨ Key Features
📊 Pricing Models
European Options: Black-Scholes-Merton closed-form solution

American/European Options: CRR Binomial Tree (50 steps default)

Option Types: Both call and put options supported

📈 Greeks Calculation
Delta: First derivative of option price with respect to underlying

Gamma: Second derivative (convexity)

Vega: Sensitivity to volatility changes

🤖 Telegram Bot Commands
Command	Description
/start	Welcome message and introduction
/help	Detailed instructions and usage guide
/price	Interactive option pricing wizard
/test	Model verification with pre-set values
/live <ticker>	Fetch real-time stock prices via Yahoo Finance
🗂️ Project Structure
text
big_data_ha4_Gideon_Ofosuhene/
├── bot.py                    # Main Telegram bot implementation
├── option.py                 # Core pricing models and Greeks
├── README.md                 # Project documentation (this file)
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (bot token)
├── HA04_Heleti.pdf          # Final written submission
└── Heleti.ipynb             # Jupyter notebook for development/testing
🚀 Quick Start
1. Prerequisites
bash
# Clone the repository
git clone <repository-url>
cd big_data_ha4_Edwin_Heleti

# Create and activate virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
2. Installation
bash
# Install required packages
pip install -r requirements.txt
3. Configuration
Create a .env file in the project root:

env
TELEGRAM_BOT_TOKEN=your_actual_bot_token_here
(Security Note: The token is stored in .env, not hardcoded in the source files)

4. Launch the Bot
bash
python bot.py
🧪 Model Verification
Use the /test command to verify correct implementation:

Black-Scholes call/put pricing

Binomial tree convergence

Greeks calculation accuracy

✅ Assignment Requirements
Requirement	Status	Implementation Details
European option pricing	✅	Black-Scholes-Merton formula
American option pricing	✅	CRR Binomial Tree (50 steps)
Greeks calculation	✅	Delta, Gamma, Vega
Working Telegram bot	✅	Fully interactive with conversation flow
.env configuration	✅	Secure token storage
Submission structure	✅	All required files included
🎓 Extra Features (Beyond Requirements)
Real-time stock price fetching via Yahoo Finance

Interactive pricing wizard with validation

Comprehensive error handling

Self-testing functionality

Clean user interface with formatting

📚 Theoretical Foundations
Black-Scholes-Merton Model
Used for European option pricing, assumes:

Constant volatility and risk-free rate

Geometric Brownian motion for stock prices

No transaction costs or dividends (basic implementation)

CRR Binomial Model
Discrete-time model for option pricing

Supports early exercise (American options)

Converges to Black-Scholes as steps increase

Provides Delta estimation through tree traversal

📖 References
Black, F. & Scholes, M. (1973) - The Pricing of Options and Corporate Liabilities

Cox, J.C., Ross, S.A., & Rubinstein, M. (1979) - Option Pricing: A Simplified Approach

Hull, J.C. - Options, Futures and Other Derivatives

📞 Contact & Support
Telegram Bot: @HeletiBot

Author: Heleti Edwin

Course: Big Data Analytics, Home Assignment 4

⚠️ Important Notes
This implementation is for educational purposes

Real-world trading requires additional considerations

Always verify calculations with multiple sources for financial decisions

The binomial tree model uses 50 steps by default; accuracy increases with more steps

