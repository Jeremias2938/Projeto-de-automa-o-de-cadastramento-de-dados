código feito pra automação de cadastramento de dados, utilizando as bibliotecas pyautogui, time, pandas.

o projeto tem comentários explicando o passo a passo, caso você queira aumentar o tempo de espera pra o código começar basta mexer nos segundos no código: time.sleep() e coloque dentro o tempo que acha nescessário, exemplo time.sleep(5) o 5 significa 5seg.

eu fiz o projeto como se eu estivesse dividindo a tela, na esquerda eu deixo o Visual Studio Code aberto, e quando dou o run code, ele abre o chrome no lado direito e inicia o processo de automação, obs: não pode ficar clicando na tela ou mexendo no código durante a operação de automação!

caso a sua tela não tenha o mesmo tamanho da minha, eu fiz um código auxiliar, ele vai mostrar aonde você deve alterar aonde o comando tem que clicar, basta você entrar na aba do auxiliar.py, dá o run code e deixa o mouse encima do campo email. Assim ele vai te mmostar a localização exata do campo na sua tela, logo após você faz o ajuste no codigo.py aonde está o:
 passo 2 tem o código pyautogui.click(x=840, y=319) basta alterar a localização nele, sempre lembrando que quando a tela estiver divida é uma localização, caso a tela esteja full Screen, é outra localização.

caso o código esteja clicando em outra área da tela no cadastramento, você faz o mesmo passo a passo no que foi citado a cima, só que a modificação vai ser no:
#Passo 4 Cadastrar 1 produto
    # codigo
    pyautogui.click(x=840, y=235)

caso você tenha feita essas alterações e mesmo assim na hora de cadastrar os produtos estiver clicando aonde não deveria, sugiro que no site aonde tem o formulario de cadastro de produtos clique a opção Limpar, fecha a guia e refaz o processo do run code.

obs: qualquer email e senha no site serve pra logar, mesmo que não exista.