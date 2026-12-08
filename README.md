# 💙 YYGS 

Um pequeno projeto em Python criado para acompanhar a espera pelo resultado do **Yale Young Global Scholars (YYGS)**.

Mais do que uma simples contagem regressiva, esse pequeno projeto reúne algumas informações úteis em um único painel de terminal: horário de Brasília e Nova York, tempo restante até a divulgação do resultado, condições climáticas de Maceió e cotação do dólar.

## ✨ Funcionalidades

O painel é atualizado automaticamente a cada segundo e apresenta:

- **Relógios internacionais:** mostra os horários atuais de Brasília e Nova York, considerando os respectivos fusos horários.
- **Contagem regressiva:** calcula o tempo restante até a data prevista para a divulgação dos resultados do YYGS.
- **Barra de progresso:** representa visualmente o avanço do período de espera.
- **Clima de Maceió:** consulta temperatura, sensação térmica, umidade, precipitação e velocidade do vento.
- **Cotação do dólar:** apresenta a cotação mais recente do dólar em relação ao real e algumas conversões de valores.
- **Mensagens motivacionais:** exibe frases diferentes ao longo do tempo para tornar a espera um pouco mais leve.

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem utilizada para desenvolver toda a aplicação.
- **Requests:** responsável pelas requisições HTTP às APIs externas.
- **Datetime e ZoneInfo:** utilizados para trabalhar com datas, horários e fusos internacionais.
- **Time:** controla os intervalos de atualização e o tempo de execução.
- **OS:** permite limpar o terminal tanto no Windows quanto no Linux.

## 🌐 APIs utilizadas

O projeto utiliza duas APIs públicas para obter informações atualizadas:

| API | Finalidade |
|---|---|
| [Open-Meteo](https://open-meteo.com/) | Consulta das condições climáticas de Maceió. |
| [Frankfurter](https://frankfurter.dev/) | Consulta da cotação do dólar em relação ao real. |

Para evitar requisições desnecessárias, foi implementado um sistema simples de cache. Assim, as informações são armazenadas temporariamente e consultadas novamente somente quando o período de validade termina.

O clima possui intervalo de atualização de 10 minutos, enquanto a cotação do dólar é armazenada por 1 hora.

## 🚀 Como executar

### 1. Clone o repositório

```bash
git clone URL_DO_SEU_REPOSITORIO
```

### 2. Entre na pasta do projeto

```bash
cd contador-yygs
```

### 3. Instale a dependência

```bash
pip install requests
```

### 4. Execute o programa

```bash
python main.py
```

Não é necessário configurar chaves de API ou arquivos adicionais para executar o projeto.

## 📚 Aprendizados

O desenvolvimento deste projeto foi uma oportunidade de praticar conceitos importantes da programação, especialmente:

- Consumo de APIs e tratamento de respostas JSON.
- Manipulação de datas, horários e fusos internacionais.
- Utilização de estruturas de repetição e funções.
- Tratamento de exceções e possíveis falhas de conexão.
- Implementação de cache para otimizar requisições.
- Formatação de informações e interação com o terminal.

## 💭 Por trás do projeto

Este projeto nasceu de uma expectativa pessoal: a espera pelo resultado de uma candidatura ao Yale Young Global Scholars.

A ideia foi transformar essa ansiedade em algo produtivo, utilizando programação para construir um painel que acompanhasse não apenas o tempo, mas também alguns detalhes do cotidiano durante essa jornada.

Afinal, Maceió pode estar longe de Yale no mapa, mas não nos meus sonhos.

**Independentemente do resultado, a trajetória continua.** 

---

*Desenvolvido com Python e um pouquinho de ansiedade.*