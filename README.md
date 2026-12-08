# Base KPI ServiceNow

Automatiza a exportação de chamados abertos e de chamados fechados atualizados recentemente no ServiceNow. Depois, combina os relatórios em uma planilha Excel e remove os arquivos baixados quando a combinação é concluída com sucesso.

## Pré-requisitos

- Python 3
- Google Chrome
- Acesso autorizado ao workspace do ServiceNow usado pelos scripts
- Pacotes Python:

```powershell
python -m pip install openpyxl playwright
```

## Configuração

Edite o arquivo `pasta.json`, localizado na pasta do projeto. Em caminhos do Windows, use barras invertidas duplicadas (`\\`):

- `caminho_download`: pasta com permissão de escrita onde os relatórios serão baixados.
- `arquivo_destino`: caminho completo da planilha Excel de destino. O arquivo precisa existir e ter os cabeçalhos na primeira linha, começando pela coluna B. A coluna A recebe a data da extração.

## Fluxo do processo

```mermaid
flowchart TD
    A([Início: executar main.py]) --> B[Carregar caminhos de pasta.json]
    B --> C[Exportar backlog fechado atualizado desde ontem]
    C --> D[Localizar arquivo backlog_closed baixado]
    D --> E[Exportar backlog aberto]
    E --> F[Localizar arquivo backlog_open baixado]
    F --> G[Combinar relatórios e acrescentar data da extração]
    G --> H[Salvar no arquivo_destino]
    H --> I[Remover os relatórios baixados]
    I --> J([Fim])
```

## Como executar

No terminal, acesse a pasta do projeto e execute:

```powershell
python main.py
```

O Chrome será aberto e os scripts exportarão os relatórios de backlog fechado e aberto. Os dados serão combinados em `arquivo_destino`, com novas linhas adicionadas após os dados existentes. Os arquivos de origem baixados serão removidos quando a combinação for concluída com sucesso.

## Gerar executável no Windows

Com o ambiente virtual ativado, instale o PyInstaller e gere uma distribuição em uma pasta:

```bat
python -m pip install pyinstaller
pyinstaller --onedir --console --icon "icone.ico" --name "Extração de Base BI SNOW - OP" main.py
```

Copie `pasta.json` para `dist\Extração de Base BI SNOW - OP\`, ao lado do executável. Distribua a pasta inteira; não apenas o `.exe`. O computador que executar a automação também precisa ter o Google Chrome instalado.

Antes de iniciar, a automação pede a data inicial dos chamados fechados no formato `DD/MM/AAAA`. Informe a última data da qual deseja buscar alterações. Por exemplo, após executar na sexta e voltar na segunda, informe a sexta-feira; após executar na terça e voltar na quinta por causa de um feriado na quarta, informe a terça-feira. Se a data estiver vazia ou inválida, o programa pedirá novamente. A data não é salva: informe-a em cada execução. Um arquivo `ultima_execucao.txt` deixado por versões anteriores não é mais utilizado.
