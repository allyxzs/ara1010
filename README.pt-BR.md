<p align="center"><img src="assets/logo.svg" width="110" alt="ARA 1010 logo"></p>

# ARA 1010 — Monitor de Oceanos

[English](README.md) · [**Português**](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

> Suas boias num painel de ponte: temperatura, pH, ondas e maré — com alertas que você pode auditar.

O ARA 1010 acompanha uma pequena rede de boias oceânicas a partir de leituras que **você** informa (seus instrumentos, exportação de planilha, diário do porto). Cada boia ganha um status — ok, atenção ou alerta — por limiares simples e documentados: anomalia de temperatura vs média sazonal, pH (acidificação), altura significativa de ondas, anomalia de maré e oxigênio dissolvido. Sem satélite, sem nuvem: roda totalmente na sua máquina.

## O que faz

- **Painel de boias** — um cartão por boia com temperatura grande, anomalia, pH, ondas, maré e oxigênio.
- **Alertas auditáveis** — cada sinalização nomeia seu limiar; sem caixa-preta.
- **Resumo da rede** — contagens ok/atenção/alerta, temperatura e pH médios, ondas máximas, boia mais quente.
- **Interface trilíngue** — inglês (padrão), português e espanhol, preferência salva no navegador.
- **API local + CLI** — `POST /api/monitor` ou arquivo JSON com suas leituras.

## Demonstração

```console
$ ./bin/ara1010 demo
ARA 1010 — Ocean Monitor · demo (fictional buoys, 2026-12-17)
Boia Norte         27.8 °C (+2.2)  pH 7.92  waves 1.8 m  [alert]
    - [alert] Sea temperature well above seasonal baseline (2.2)
    - [warn] Low pH — acidification watch (7.92)
...
network: 4 buoys · 2 ok · 0 warn · 2 alert · mean 26.18 °C · mean pH 7.945 · max waves 4.6 m
```

<p align="center"><img src="assets/print.png" width="820" alt="Monitor de Oceanos screenshot"></p>

<p align="center"><img src="assets/grafico.svg" width="720" alt="Gráfico do painel da demo gerado pelo próprio código"></p>

## Como rodar

```console
./bin/ara1010 demo                      # boias fictícias da demo
./bin/ara1010 monitor exemplo/boias.json  # suas leituras (JSON)
./bin/ara1010 grafico assets/grafico.svg  # regenera o gráfico
./bin/ara1010 serve                     # http://127.0.0.1:10100
make check                               # testes + diff do gráfico
```

Requer Python 3.10+ (só biblioteca padrão, zero dependências). O servidor escuta só em `127.0.0.1:10100`.

## API

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1010","porta":10100}` |
| `GET /api/demo` | Boias da demo avaliadas + resumo da rede |
| `POST /api/monitor` | `{"buoys":[...]}` → status, alertas e resumo |

## Testes

```console
make check
```

O unittest cobre o resumo da demo, limiares de alerta, gráfico determinístico, API HTTP, chaves idênticas nos dicionários EN/PT/ES e READMEs interligados.

## Privacidade

Local e privado: as leituras nunca saem da sua máquina, sem requisições externas, CDNs nem telemetria; o servidor escuta só em `127.0.0.1`.

## Limites honestos

Os limiares são simples e as leituras só valem o que valem seus instrumentos. Este painel **não** substitui serviços oficiais oceanográficos, meteorológicos ou de segurança marítima, avisos de navegação, tábuas de maré da autoridade hidrográfica nem o julgamento da capitania. **Nunca navegue só por esta página.**

## Licença

MIT © 2026 allyxzs — use, faça fork, fique de olho no mar.
