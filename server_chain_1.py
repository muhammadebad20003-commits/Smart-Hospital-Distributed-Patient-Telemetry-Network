# Smart Hospital Scenario: Department 1 (Triage) -> forwards to Dept 2 (Lab)
import Pyro4
import chainTopology

current_server = "1"
next_server = "2"

servername = "example.chainTopology." + current_server

daemon = Pyro4.core.Daemon()
obj = chainTopology.Chain(current_server, next_server)
uri = daemon.register(obj)
ns = Pyro4.locateNS()
ns.register(servername, uri)

print(f"[Hospital Dept server_{current_server}] Started.")
daemon.requestLoop()