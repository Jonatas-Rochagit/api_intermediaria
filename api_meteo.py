import requests
from flask import Flask, request, jsonify
import os

app = Flask(__name__)

@app.route('/meteo', methods=['GET'])
def meteo():
    # Data do evento (ou padrão)
    data_evento = request.args.get('data', '2025-09-29')
    cidade = request.args.get('cidade', 'Aurora')

    chave_api = '0d9939c7729b4e2f982163624252709'
    if not chave_api:
        return jsonify({"erro": "API key não configurada"}), 500

    url = f"http://api.weatherapi.com/v1/forecast.json?key={chave_api}&q={cidade}&dt={data_evento}&lang=pt"
    resp = requests.get(url)

    if resp.status_code != 200:
        return jsonify({"erro": "Falha ao consultar WeatherAPI", "detalhes": resp.text}), resp.status_code

    data = resp.json()
    try:
        dia = data['forecast']['forecastday'][0]['day']
        condicao = dia['condition']['text']
        temp_max = dia['maxtemp_c']
        temp_min = dia['mintemp_c']

        previsao = (
            f"A previsão para {data_evento} em {cidade} é {condicao}, "
            f"com máxima de {temp_max}°C e mínima de {temp_min}°C."
        )
    except Exception:
        previsao = "Não foi possível extrair a previsão da resposta da API."

    return jsonify({"data": data_evento, "previsao": previsao})

if __name__ == '__main__':
    app.run(port=3000, debug=True)


    #http://127.0.0.1:3000/meteo?cidade=Sao%20Paulo&data=2025-10-01 exemplo de url valida 