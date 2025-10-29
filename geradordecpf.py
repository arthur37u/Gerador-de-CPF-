import random
def gerar9numeros ():
   novedigitos = ''
   for i in range(9):
    novedigitos += str(random.randint(0,9))
   return novedigitos
def penultimodigitocpf():
 contador = 10
 numerosoma = 0
 numero= gerar9numeros()
 while True:
  herdar = input("DESEJA GERAR UM CPF OU VER OS 2 ULTIMOS DIGITOS DE UM CPF?? (1)GERAR (2)VERIFICAR DIGITOS (3)SAIR \n")
  if(herdar == '1'):
   numero = numero.replace("." ,"").replace("-","") 
   break
  elif(herdar == '2'):
    numero = input("DIGITE OS PRIMEIROS 9 DIGITOS DO CPF  \n")
    numero = numero.replace("." ,"").replace("-","")
    if(len(numero)) != 9:
     print("DIGITE APENAS 9 DIGITOS DO CPF ") 
     continue
    if(numero.isnumeric() == False):
     print("O NÚMERO CONTINUADO CONTÉM LETRAS OU CARACTERES ESPECIAIS") 
     continue
    break
  elif(herdar == "3"):
    print(f"SAINDO \n")
    break
  else:
    print("DIGITE UM VALOR VÁLIDO...")
    continue
 for i in range(len(numero)):
  numerosoma = (int(numero[i]) * contador) + numerosoma
  contador -= 1
 numerosoma = (numerosoma*10)%11
 if numerosoma >9:
  numerosoma =0
 numero = numero + str(numerosoma)
 return numero
def ultimodigitocpf():
 contador = 11
 numero = penultimodigitocpf()
 soma = 0
 for i in range(len(numero)):
   soma = (int(numero[i]) * contador) + soma
   contador -= 1
 soma = (soma *10)%11
 numero = numero + str(soma)
 print(f"O CPF GERADO FOI {numero}")
 return numero
numero2 = ultimodigitocpf() 

