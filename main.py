import yfinance as yf
import pandas as pd

salario = float(input("Digite seu salário: R$"))
gastos = float(input("Digite seus gastos: R$"))

saldo = salario - gastos

tickers_ibov = ['ABEV3.SA',"PETR4.SA","VALE3.SA","ITUB4.SA"]

print(f"Saldo Restante = R${saldo}")

dados = yf.download(tickers_ibov, period="1d")
fechamento = dados['Close']

print("\nIsto é para caso seja comprada apenas uma ação\n")

for ticker in tickers_ibov:
    preco = fechamento[ticker].iloc[-1]
    saldo = saldo - preco
    
    if saldo < 0:
        print("Você não tem mais saldo!\n")
        break
    
    print(f"{ticker}")
    print(f"Preço da ação {preco:.2f}")
    print(f"Saldo restante após a compra {saldo:.2f}\n")       