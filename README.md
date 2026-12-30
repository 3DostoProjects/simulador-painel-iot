# Simulador do painel IoT

A tela do painel IoT da DostoLab com dados simulados, para desenhar e testar o visual sem ligar nenhuma placa.

Material aberto e gratuito para consulta, estudo e download. É a minha forma de retribuir o que aprendi com a comunidade open source.

## O que faz

- Gera valores aleatórios de joystick, acelerômetro e botões a cada atualização.
- Mostra os mesmos mostradores, o plano de inclinação e o estado dos botões do painel real.
- Os botões de LED e buzzer aparecem na tela, mas não acionam nada.

## Tecnologias

Python, Streamlit e Plotly.

## Como usar

```bash
pip install -r requirements.txt
python3 -m streamlit run preview.py
```

## Projeto completo

A versão que recebe os dados da placa por MQTT está no [Painel IoT com ESP32 e MQTT](https://github.com/3DostoProjects/painel-iot-esp32-mqtt).

## Licença

MIT. Veja o arquivo [LICENSE](LICENSE).

---

**Dostoiewsky Carvalho** | [DostoLab Tecnologia LTDA](https://dostolab.com.br)
