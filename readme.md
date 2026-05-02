# 📊 Dashboard Interativo COVID-19 (Brasil)

Este projeto é um painel de monitoramento interativo que visualiza a evolução dos dados da COVID-19 no Brasil. A aplicação permite filtrar informações por data e localização geográfica através de um mapa interativo, oferecendo uma visão detalhada tanto a nível nacional quanto estadual.

Este dashboard foi desenvolvido com base nos ensinamentos da **Asimov Academy**, com diversas atualizações de compatibilidade para as versões mais recentes do ecossistema Dash/Plotly e melhorias na interface de usuário (UI).

---

## 🚀 Funcionalidades

- **Mapa Coroplético Interativo:** Visualização da distribuição de casos por estado com suporte a zoom e detalhes ao passar o mouse (hover).
- **Seletor de Datas Dinâmico:** Calendário integrado para consultar o histórico de qualquer período da pandemia.
- **Indicadores em Tempo Real:** Cartões (Cards) que exibem instantaneamente os números de casos recuperados, confirmados e óbitos.
- **Gráficos de Evolução:** Alternância inteligente entre gráficos de linha (para dados acumulados) e gráficos de barras (para novos casos diários).
- **Filtro Geográfico por Clique:** Ao clicar em um estado no mapa, todos os indicadores e gráficos são filtrados automaticamente para essa região.

---

## 🛠️ Tecnologias Utilizadas

- **[Python](https://www.python.org/):** Linguagem de programação principal.
- **[Dash](https://dash.plotly.com/):** Framework para a criação da interface web.
- **[Plotly](https://plotly.com/python/):** Biblioteca para geração de gráficos e mapas interativos.
- **[Pandas](https://pandas.pydata.org/):** Processamento e manipulação de bases de dados.
- **[Dash Bootstrap Components](https://dash-bootstrap-components.opensource.faculty.ai/):** Estilização e componentes de layout responsivo.
- **[Mapbox](https://www.mapbox.com/):** Motor de renderização para mapas geográficos detalhados.

---

## 📂 Estrutura de Arquivos

```text
Dashcovid19/
│
├── assets/                 # Estilos CSS e imagens
│   └── style.css           # Personalização do tema escuro e correção de contraste
│
├── geojson/                # Dados geográficos
│   └── brazil_geo.json     # Fronteiras dos estados brasileiros (formato JSON)
│
├── .mapbox_token           # Arquivo com a chave de API do Mapbox (obrigatório)
├── dashboard.py            # Código-fonte principal da aplicação
├── df_states.csv           # Dados processados por estado
└── df_brasil.csv           # Dados processados a nível nacional