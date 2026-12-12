import pandas as pd
import datetime

def sendEmail(to, sub, msg):
    print(f"Email to {to} send with subject: {sub} and message {msg}")

if __name__== "__main__":
    df = pd.read_excel("data.xlsx")
    # print(df)
    today = datetime.datetime.now().strftime("%d-%m")
    # print(type(today))

    for index, item in df.iterrows():
        # print(index, item["Birthday"])
        bday = item["Birthday"].strftime("%d-%m")
        print(bday)
