# Tutorial de Logging Simples em Python 📝

Este projeto tem como objetivo ensinar os conceitos básicos sobre **Níveis de Log** no Python de forma simples e direta, ideal para quem está iniciando os estudos ou querendo entender como implementar registros (`logs`) nas suas aplicações.

## O que são Logs?
Os logs funcionam como um 'diário' da sua aplicação, onde você registra eventos importantes que acontecem durante a execução do código. Eles são essenciais para encontrar erros sem precisar depender apenas do erro na tela do terminal.

## O que você vai aprender
Este script simples em Python (`main.py`) demonstra:
- Como configurar a biblioteca nativa `logging`.
- Como salvar os logs em um arquivo de texto (`meu_app.log`).
- Como formatar a mensagem do log para incluir data, hora, nome e nível do erro.
- Como registrar um erro utilizando estrutura estruturada `try/except`.

## Níveis de Log Disponíveis
O arquivo foca em explicar os diferentes graus de severidade de um log:

1. **DEBUG**: Informação detalhada. Use apenas quando estiver caçando bugs.
2. **INFO**: Confirmação de que ações esperadas ocorreram (ex: "Sistema iniciado").
3. **WARNING**: Aviso de que algo inesperado aconteceu, mas o programa continua funcionando.
4. **ERROR**: Um erro mais grave ocorreu, usualmente falhando em alguma função, mas o script principal não caiu.
5. **CRITICAL**: Erro fatal. Algo quebrou feio (ex: Banco de dados caiu).

## Como rodar
Certifique-se de que tenha o Python instalado em seu computador.

1. Clone esse repositório ou baixe os arquivos.
2. Abra o terminal na pasta do projeto.
3. Execute o script principal:
   ```bash
   python main.py
   ```
4. Veja o arquivo `meu_app.log` que será criado (ou atualizado) com os registros de inicialização e o erro simulado de divisão por zero!

---
*Projeto criado para fins educacionais de quem está estudando Python e boas práticas.*
