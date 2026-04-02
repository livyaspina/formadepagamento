preco = float(input("Informe o preço de sua compra: R$"))

print('''FORMAS DE PAGAMENTO
[1] dinheiro
[2] à vista cartão
[3] 2x no cartão
[4] 3x ou mais no cartão''')

opcao = int(input("Qual será a opção? "))
if opcao == 1:
    total = preco - (preco * 0.1)
    print("Sua compra de R${} vai custar {:.2f}".format(preco, total))
elif opcao == 2:
    total = preco - (preco * 0.05)
    print("Sua compra de R${} vai custar {:.2f}".format(preco, total))
elif opcao == 3:
    total = preco
    parcela = total / 2 
    print("Sua compra será parcelada em 2x de R${:.2f}".format(parcela))
else: 
    parcela = int(input("Quantas parcelas? "))
    total = preco + (preco * 0.2 * parcela) 
    prestacao = total / parcela
    print('''Sua compra será parcela em {}x de R${:.2f} c/ juros.
    Sua compra de {} vai custar R${:.2f}.'''.format(parcela, prestacao, preco, total))
    
    