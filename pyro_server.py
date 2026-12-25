# Smart Hospital Scenario: Central Reception Server using Pyro4
import Pyro4

class Server(object):
    @Pyro4.expose
    def welcomeMessage(self, name):
        return f"Hi welcome to Smart Hospital, {str(name)}"

def startServer():
    server = Server()
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(server)
    ns.register("server", uri)
    print("[Reception Server] Ready. Object uri =", uri)
    daemon.requestLoop()

if __name__ == "__main__":
    startServer()