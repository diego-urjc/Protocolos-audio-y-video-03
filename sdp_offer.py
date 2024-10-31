"""
Ejemplo de cliente UDP, usando asyncio
"""
import asyncio

import sdp_transform

message = {'version': 0,
  'origin': {'username': 'user',
    'sessionId': 434222,
    'sessionVersion': 0,
    'netType': 'IN',
    'ipVer': 4,
    'address': '127.0.0.1'},
  'name': 'Session',
  'timing': {'start': 0,
    'stop': 0},
  'connection': {'version': 4,
    'ip': '127.0.0.1'},
  'media': [{'rtp': [{'payload': 0, 'codec': 'PCMU', 'rate': 8000},
                     {'payload': 96, 'codec': 'opus', 'rate': 48000}],
             'type': 'audio',
             'port': 54400,
             'protocol': 'RTP/SAVPF',
             'payloads': '0 96',
             'ptime': 20,
             'direction': 'sendrecv'},
            {'rtp': [{'codec': 'H264', 'payload': 97, 'rate': 90000},
                    {'codec': 'VP8', 'payload': 98, 'rate': 90000}],
             'type': 'video',
             'port': 55400,
             'protocol': 'RTP/SAVPF',
             'payloads': '97 98',
             'direction': 'sendrecv'}]}

sdp_str = sdp_transform.write(message)
echo_server_addr = ("127.0.0.1", 9999)
my_addr = ("127.0.0.1", 0)


class ReceiverProtocol:
    """Clase para implementar un receptor UDP."""

    def __init__(self, recepcion_terminada):
        """Registra futuro para poder señalar final de la operación."""

        self.recepcion_terminada = recepcion_terminada

    def connection_made(self, transport):
        # Registra el transporte para poder cerrarlo luego
        print("Conexion establecida")
        self.transport = transport

    def datagram_received(self, data, addr):
        # Cuando recibimos un mensaje, terminamos la operación.
        print("Mensaje recibido", data.decode())
        self.recepcion_terminada.set_result(True)

    def error_received(self, error):
        print("ReceiverProtocol object: error received:", error)

    def connection_lost(self, exc):
        """Al cerrar la conexión, finalizamos el futuro."""
        print("Conexion cerrada")


def udp_endpoint():
    """Función creadora (factoría) de "protocolos" receptores UDP."""

    # Get a reference to the event loop as we plan to use
    # low-level APIs.
    loop = asyncio.get_running_loop()
    recepcion_terminada = loop.create_future()
    endpoint = ReceiverProtocol(recepcion_terminada)
    return endpoint


async def main():
    # Corrutina que va a crear un receptor UDP
    # Hay que lanzarla antes de enviar el mensaje,
    # para poder recibir la respuesta.
    loop = asyncio.get_running_loop()
    co_receiver = loop.create_datagram_endpoint(
        udp_endpoint,
        local_addr = my_addr
    )
    transport, protocol = await co_receiver

    # Envía mensaje al servidor de echo
    print('Mensaje enviado:', sdp_str)
    transport.sendto(sdp_str.encode(), addr=echo_server_addr)

    await protocol.recepcion_terminada
    transport.close()


if __name__ == "__main__":
    # Comienza la ejecución asíncrona con una corrutina, main()
    asyncio.run(main())
