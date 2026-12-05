from winotify import Notification
from datetime import datetime


def enviar_notificacao_windows_generica(mensagem):
    notificacao = Notification(
        app_id="Teste de notificação",
        title="Teste!!",
        msg=mensagem,
        duration="short"
    )
    notificacao.show()

def main():

    hoje = datetime.now()

    # mensagem de processamento genérico
    mensagem = (
        f"Teste de notificação no windows\n"
        f"Segunda linha\n"
        f"Terceira linha: {hoje.strftime('%d/%m/%Y %H:%M')};"
    )
    enviar_notificacao_windows_generica(mensagem)

# isso aqui serve para se o script for importado para outro script, ele não executa o main() automaticamente, 
# mas se for executado diretamente (via linha de comando ou agendado), ele chama a função main() e executa.
if __name__ == "__main__":
    main()
