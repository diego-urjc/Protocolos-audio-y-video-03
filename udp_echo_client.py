"""
Ejemplo de cliente UDP, usando asyncio
"""
import asyncio

message = "Hola"

echo_server_addr = ("127.0.0.1", 9999)
my_addr = ("127.0.0.1", 0)


class ReceiverProtocol:
    """Clase para implementar un receptor UDP."""

    def __init__(self, recepcion_terminada):
        """Registra futuro para poder señalar final de la operación."""

        print("ReceiverProtocol object: creating")
        self.recepcion_terminada = recepcion_terminada

    def connection_made(self, transport):
        # Registra el transporte para poder cerrarlo luego
        print("ReceiverProtocol object: connection made")
        self.transport = transport

    def datagram_received(self, data, addr):
        # Cuando recibimos un mensaje, terminamos la operación.
        print("ReceiverProtocol object: received ", data.decode())
        self.recepcion_terminada.set_result(True)

    def error_received(self, error):
        print("ReceiverProtocol object: error received:", error)

    def connection_lost(self, exc):
        """Al cerrar la conexión, finalizamos el futuro."""
        print("Connection closed")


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
        local_addr=my_addr
    )
    transport, protocol = await co_receiver

    # Envía mensaje al servidor de echo
    print('Sending:', message)
    transport.sendto(message.encode(), addr=echo_server_addr)

    await protocol.recepcion_terminada
    print("Main: going to close transport (socket), just in case")
    transport.close()


if __name__ == "__main__":
    # Comienza la ejecución asíncrona con una corrutina, main()
    asyncio.run(main())
