# Empirical Finance - Lecture 1: a first look at real market data in Python
# Data: daily stock data for 2025 (CRSP) for AAPL, MSFT, AMZN and SPY

# load the packages (toolboxes) we need
import pandas as pd                 # pandas: work with data tables
import matplotlib.pyplot as plt     # matplotlib: make plots
import os                           # os: check which files are in your folder
import urllib.request               # urllib: download a file from a link

# get the data: paste the Lecture 1 data link from Canvas between the quotes
# (the link ends in dl=1). The file is downloaded only the first time you run this;
# after that, the saved copy in your folder is used.
data_link = ""

# (do not change the lines below)
data_file = "Lecture_1_data.parquet"
if not os.path.exists(data_file):                           # only the first time
    if not data_link:                                       # no link pasted yet
        raise RuntimeError("STOP: paste the Lecture 1 data link from Canvas into data_link, "
                           "save, and run again.")
    urllib.request.urlretrieve(data_link, data_file)

# read the data into a table called df (short for "data frame")
try:
    df = pd.read_parquet(data_file)
except Exception:
    os.remove(data_file)                                    # delete the bad download
    raise RuntimeError("STOP: the data did not download. Copy the Lecture 1 data link from "
                       "Canvas again (it must end in dl=1), paste it between the quotes, "
                       "save, and run again.")

# look at the data: one row per stock per day
df

# filtering: keep only the Apple rows
# .copy() creates a new, separate table in memory
df_APPLE = df[df["Ticker"]=="AAPL"].copy()

# computing a new variable (column):
# daily returns in percent (DlyRet is in decimals, e.g. 0.01 = 1%)
df_APPLE["DlyRet_p"]=df_APPLE["DlyRet"]*100

# plot AAPL daily returns over time
df_APPLE.plot(y="DlyRet_p", x="DlyCalDt")
plt.show()

# we can also add axis labels and a legend label
df_APPLE.plot(y="DlyRet_p", x="DlyCalDt", ylabel=r"Returns(%)",xlabel=r"Date", label="AAPL")
plt.show()

# we can also plot cumulative returns since January 2
# (adding up daily returns is an approximation; it ignores compounding)
df_APPLE["C_DlyRet_p"]=df_APPLE["DlyRet_p"].cumsum()
df_APPLE.plot(y="C_DlyRet_p", x="DlyCalDt", ylabel=r"Cumulative Returns(%)",xlabel=r"Date", label="AAPL")
plt.show()

# What happened in April 2025? The tariff shock
# Date          Event                                                       AAPL return
# April 2       Trump announces sweeping import tariffs (after the close),  +0.31%
#               including large tariffs on China
# April 3       Investors expect higher manufacturing and import costs;     -9.25%
#               more than $300 billion of Apple's market value erased
# April 4       China announces retaliatory tariffs                         -7.29%
# April 7-8     Trade tensions escalate                                     -3.67%, -4.98%
# April 9       Trump announces a 90-day pause on many tariffs              +15.33%
# April 10      White House clarifies that tariffs on China reach 145%      -4.24%
# April 11-14   Electronics get temporary tariff exemptions                 +4.06%, +2.21%

# we can add a vertical line to mark the event
df_APPLE.plot(y="C_DlyRet_p", x="DlyCalDt", ylabel="Cumulative Returns (%)", xlabel="Date", label="AAPL")
plt.axvline(pd.Timestamp("2025-04-03"), color="black", linestyle=":", label="April 3: first trading day after tariff announcement")
plt.legend()
plt.show()

# Coming later in the course: the bid-ask spread
# The data also has the closing bid (DlyBid) and ask (DlyAsk) prices.
# The difference is the bid-ask spread, a key measure of liquidity (the cost of trading).
# We will study it in detail later, but computing it takes one line:
# df_APPLE["spread"] = df_APPLE["DlyAsk"] - df_APPLE["DlyBid"]
# Question to think about: did Apple's spread widen during the tariff crash?
