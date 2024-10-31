"""
Ejemplo de servidor UDP, usando asyncio
"""

import asyncio
import sdp_transform

class EchoServerProtocol:
    """Clase para implementar un servidor UDP.

    Tiene que proporcionar las siguientes funciones:
    * connection_made(), que se llamará cuando se "conecta"
        (el socket que usa queda configurado). Devuelve un objeto
        de tipo `transport`, que se puede usar para enviar mensajes.
    * datagram_received(), que se llamará cuando se recibe un mensaje.
        Recibe como parámetros el mensaje y la dirección del emisor.
    """

    def connection_made(self, transport):
        print("Servidor listo")
        self.transport = transport

    def datagram_received(self, data, addr):
        message = data.decode()
        sdp_dict = sdp_transform.parse(message)

        # Cambia el puerto de cada entrada en "media"
        for media in sdp_dict.get("media", []):
            media["port"] = 34222  # Cambia el valor de "port"

        sdp_str2 = sdp_transform.write(sdp_dict)

        print(f"Mensaje recibido  {addr}: {message}")
        print(f"Mensaje enviado  {addr}: {sdp_str2}")
        self.transport.sendto(sdp_str2.encode(), addr)


def udp_endpoint():
    """Función que crea un servidor UDP, y lo devuelve. """
    endpoint = EchoServerProtocol()
    return endpoint


async def main():
    print("Comenzando...")
    # Necesitamos una referencia al gestor de eventos (event loop)
    # para poder crear luego un servidor UDO usándolo.
    loop = asyncio.get_running_loop()

    # Corrutina que va a crear un servidor UDP
    co_server = loop.create_datagram_endpoint(
        udp_endpoint,
        local_addr=('127.0.0.1', 9999))
    print("Corrutina para el servidor creada, vamos a esperarla...")
    transport, protocol = await co_server

    # Necesitamos algo para que no termine el programa principal,
    # con lo que terminaría también el servidor. Como no tenemos nada
    # que hacer, simplemente quedamos esperando.
    await asyncio.sleep(3600)  # Serve for 1 hour.

    # Si hay alguna excepción, cerramos el socket
    print("Cerrando el socket")
    transport.close()

if __name__ == "__main__":
    # Comienza la ejecución asíncrona con una corrutina, main()
    asyncio.run(main())
