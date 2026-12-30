from rich import print
from rich.panel import Panel
from rich.table import Table

from crud import *
from models import *

def pausar() -> None:
    print()
    input("[bold yellow]Pressione [green]Enter[/] para continuar...[/]")
    

def exibir_menu() -> None:
    conteudo = (
        "[bold green] 1[/] - Cadastrar novo aluno :memo:\n"
        "[bold green] 2[/] - Listar alunos cadastrados :clipboard:\n"
        "[bold green] 3[/] - Buscar aluno por nome :magnifying_glass_tilted_left:\n"
        "[bold green] 4[/] - Atualizar dados de um aluno :pencil2:\n"
        "[bold green] 5[/] - Excluir aluno :wastebasket:\n"
        "[bold red] 0[/] - Sair :door:"
    )
    
    painel = Panel(conteudo, title="[bold yellow]Menu de Opções", subtitle="[dim]Escolha uma opção[/dim]", border_style="bold blue", padding=(1, 2))
    print(painel)

def main():
    
    while True:
        exibir_menu()
        opcao = input("Digite o número da opção desejada: ").strip()
        
        match opcao:
            case "1":
                pass
                # cadastrar_aluno()
            case "2":
                pass
                # listar_alunos()
            case "3":
                pass
                # buscar_aluno_por_nome()
            case "4":
                pass
                # atualizar_dados_aluno()
            case "5":
                pass
                # excluir_aluno()
            case "0":
                print("\n[bold red] :door: Saindo do programa... Ate logo! [/]\n")
                break
            case _:
                print("\n[bold red] :warning: Opção inválida! Tente novamente.[/]")
                pausar()
    exibir_menu()


if __name__ == "__main__":
    main()