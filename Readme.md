Projeto feito com auxílio da IA do Google, para monitorar resultados da Mega-Sena.

As APIs utilizadas são de domínio público, sugeridas pela IA do Google;
Créditos e documentação das APIs:
* Guto Alves - https://github.com/guto-alves/loterias-api
* Vanderson Guidi - https://github.com/guidi/loteria_api


A intenção é o Script rodar no Agendador de Tarefas (Task Scheduler) do windows, usando o pythonw.exe; dessa forma ele executa sem abrir nenhuma janela e o que aparece para o "usuário" é somente a notificação com os resultados, na área de notificações do windows;

Todos os arquivos de controle ficam gravados na mesma pasta do script, para simplicidade de instalação e gerenciamento.
A aplicação cria dois arquivos:
* MMS - ultimo_concurso v2.txt - guarda o número do último concurso verificado;
* MMS - contador_acumulado v2.txt - guarda o número de vezes que acumulou;

O Script executa silenciosamente e apresenta uma notificação no Painel de Notificações do windows com os resultados.

PRÉ-REQUISITOS:
* ter o python versão 3.14.2 ou superior instalado e com todas as dependências também instaladas funcionando no seu ambiente;
* dependências listadas em requirements.txt;

INSTRUÇÕES DE INSTALAÇÃO:
1 - Criar uma pasta onde vai ficar o script e seus arquivos;
2 - baixar o arquivo Monitora MegaSena v2.pyw e salvar nessa pasta que vc criou;
3 - verificar se todas as dependências estão instaladas e disponíveis, e instalar as que não estiverem;
4 - opcionalmente vc pode abrir o script no vscode e executar para ver se está tudo ok, ou executar direto com o python.
5 - agendar a execução do script da seguinte forma:
  * Criar uma tarefa no agendador de tarefas:
    * o trigger (gatilho) pode ser à sua escolha, eu agendei diário, as 21:10h (10 minutos após o horário normal dos sorteios);
    * ação: executar programa:
      * Programa: "[pasta do seu pythonw]\Python\bin\pythonw.exe"
      * Argumentos: "[pasta onde vc salvou o script]\Monitora MegaSena v2.pyw"
      * Iniciar em (isso é importante e tem que ter): [informe aqui a pasta onde vc salvou o script, sem nenhuma aspa]