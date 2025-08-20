import requests
import time
import subprocess
import json


from typing import Optional

def get_ip() -> Optional[str]:

  ip = requests.get('https://api.ipify.org')
  ip.raise_for_status()

  return ip.text if ip else None

def store_data_location():
  pass



def get_location():
  command = ['termux-location', '-p', 'gps']
  try:
    result = subprocess.run(command, capture_output=True, text=True)


    data = json.loads(result.stdout)
    
    if 'latitude' in data and 'longitude' in data:
      lat = data['latitude']
      log = data['longitude']
      prec = data.get('accuracy', 'desconhecida')
      return f'\n\tLat:{lat:.6f}\n\tLon:{log:.6f}\n\tPrecisao: {prec:.2f}m'

    else:
      return 'Localização não disponivel'


  except:
    print('Salve')


def main():
  """
  Função principal: Responsável por chamar funções e 
  realizar procedimentos.
  Observação:
    Quando estamos utilizando os dados móveis, não impor-
    ta a antena de sinal onde nós estamos conectados.
    A operadora mantêm o mesmo IP para que não ocorra 
    perda de conexão.

    Exemplo: 
        Imagine assistir a um vídeo com o endereço IP
    mudando toda hora.
  """
  ip = get_ip()

  try:
    while True:
      localizacao = get_location()
      print(f'IP:{ip}\nLocalizacao do Dispositivo:{localizacao}')
      time.sleep(15)
      
  except KeyboardInterrupt:
    print('Parando o monitoramento das redes...')


if __name__=="__main__":
  main()
