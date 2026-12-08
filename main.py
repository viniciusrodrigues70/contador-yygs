import os
import time
import requests
from datetime import datetime
from zoneinfo import ZoneInfo

BRASILIA = ZoneInfo("America/Sao_Paulo")
NOVA_YORK = ZoneInfo("America/New_York")

RESULTADO = datetime(2026, 12, 11, 23, 59, tzinfo=NOVA_YORK)
INICIO = datetime(2026, 10, 15, 23, 59, tzinfo=NOVA_YORK)

LATITUDE = -9.6498
LONGITUDE = -35.7089

ROXO = "\033[95m"
VERDE = "\033[92m"
AZUL = "\033[96m"
RESET = "\033[0m"

MENSAGENS = [
    "DEUS ESTÁ COMIGO, NÃO TENHO MEDO DE NADA.",
    "Maceió pode estar longe de Yale no mapa, mas não nos meus sonhos.",
    "Independentemente do resultado, minha trajetória continua.",
    "Que essa espera seja acompanhada de esperança e propósito.",
    "Entrega o teu caminho ao Senhor; confia nele, e ele o fará."
]

cache = {}


def limpar_cache():
    """limpa o cache de respostas da API."""
    cache.clear()
    
def limpar_tela():
    """limpa a tela do terminal no windows e no linux"""
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def buscar_json(url, validade, params=None):
    """vai consultar a API só quando a resposta guardada vence."""
    salvo = cache.get(url)
    if salvo and time.monotonic() < salvo[0]:
        return salvo[1]

    try:
        resposta = requests.get(url, params=params, timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()
    except (requests.RequestException, ValueError):
        dados, validade = None, 60  # tenta de novo em 1 minuto

    cache[url] = (time.monotonic() + validade, dados)
    return dados


def formatar_br(valor, casas=2):
    """1234.5 -> 1.234,50"""
    return f"{valor:,.{casas}f}".translate(str.maketrans(",.", ".,"))


def titulo(texto):
    print(f"\n{ROXO}{texto}{RESET}")
    print("=" * 60)


def obter_agora():
    return datetime.now(BRASILIA)


def mostrar_relogios():
    agora = obter_agora()

    titulo(" RELÓGIOS INTERNACIONAIS")

    print(f"🇧🇷 Brasília: {agora:%d/%m/%Y - %H:%M:%S}")
    print(f"🇺🇸 Nova York: {agora.astimezone(NOVA_YORK):%d/%m/%Y - %H:%M:%S}")


def mostrar_contagem():
    agora = obter_agora()
    # como são fusos diferentes, o Python converte e considera o horário de verão
    restante = int((RESULTADO - agora).total_seconds())

    titulo("⏳ CONTAGEM REGRESSIVA YYGS")

    if restante <= 0:
        print(f"{VERDE}O resultado já deveria ter sido divulgado!{RESET}")
        print("Confira seu e-mail e Applicant Status Portal.")
        return

    dias = restante // 86400
    horas = (restante % 86400) // 3600
    minutos = (restante % 3600) // 60
    segundos = restante % 60

    print(f"\n{ROXO} {dias:03d} DIAS | {horas:02d} HORAS | {minutos:02d} MIN | {segundos:02d} SEG {RESET}")

    inicio = INICIO.astimezone(BRASILIA)
    fim = RESULTADO.astimezone(BRASILIA)

    total = (fim - inicio).total_seconds()
    passado = (agora - inicio).total_seconds()

    progresso = max(0, min(100, passado / total * 100))
    blocos = int(progresso / 2.5)

    print(f"\nProgresso da espera: {formatar_br(progresso)}%")
    print("█" * blocos + "░" * (40 - blocos))


def mostrar_clima():
    titulo("🌤️ CLIMA ATUAL — MACEIÓ")

    parametros = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,wind_speed_10m",
        "timezone": "America/Maceio"
    }

    dados = buscar_json("https://api.open-meteo.com/v1/forecast", 600, parametros)

    try:
        clima = dados["current"]

        print(f"Temperatura: {formatar_br(clima['temperature_2m'], 1)} °C")
        print(f"Sensação térmica: {formatar_br(clima['apparent_temperature'], 1)} °C")
        print(f"Umidade: {clima['relative_humidity_2m']}%")
        print(f"Chuva: {formatar_br(clima['precipitation'], 1)} mm")
        print(f"Vento: {formatar_br(clima['wind_speed_10m'], 1)} km/h")

    except (KeyError, TypeError):
        print("Não foi possível consultar o clima.")


def mostrar_dolar():
    titulo("COTAÇÃO DO DÓLAR")

    # sem chave, a AwesomeAPI guarda a resposta por 1 minuto
    dados = buscar_json("https://economia.awesomeapi.com.br/json/last/USD-BRL", 60)

    try:
        dolar = dados["USDBRL"]
        cotacao = float(dolar["bid"])  # a API devolve os números como texto
        data = datetime.strptime(dolar["create_date"], "%Y-%m-%d %H:%M:%S")

        print(f"US$ 1 = R$ {formatar_br(cotacao)}")
        print(f"Cotação de: {data:%d/%m/%Y às %H:%M}")

        print("\nConversões:")

        for valor in [100, 500, 1000, 3000, 7500]:
            print(f"US$ {formatar_br(valor, 0)} = R$ {formatar_br(valor * cotacao)}")

    except (KeyError, TypeError, ValueError):
        print("Não foi possível consultar o dólar.")


def mensagem_motivacional():
    mensagem = MENSAGENS[obter_agora().minute % len(MENSAGENS)]

    print(f"\n{ROXO}💜 {mensagem}{RESET}")


def executar():
    os.system("cls" if os.name == "nt" else "clear")

    try:
        while True:
            limpar_tela()

            print(f"""
{ROXO}
╔════════════════════════════════════════════════════════════╗
║                  YYGS 2027 COUNTDOWN CENTER                ║
║                 YALE YOUNG GLOBAL SCHOLARS                 ║
╚════════════════════════════════════════════════════════════╝
{RESET}""")

            mostrar_relogios()
            mostrar_contagem()
            mostrar_clima()
            mostrar_dolar()
            mensagem_motivacional()

            print("\n" + "=" * 60)
            print(f"{AZUL}Atualizando em tempo real... CTRL+C para sair.{RESET}")

            time.sleep(1)

    except KeyboardInterrupt:
        print(f"\n{VERDE}Painel encerrado. Boa sorte no YYGS! 💜{RESET}")


if __name__ == "__main__":
    executar()