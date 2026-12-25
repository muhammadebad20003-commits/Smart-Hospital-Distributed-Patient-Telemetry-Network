# Smart Hospital Scenario: Department 2 (Lab) -> forwards to Dept 3 (Pharmacy)
from __future__ import print_function
import Pyro4
import chainTopology

current_server = "2"
next_server = "3"

servername = "example.chainTopology." + current_server

daemon = Pyro4.core.Daemon()
obj = chainTopology.Chain(current_server, next_server)
uri = daemon.register(obj)
ns = Pyro4.locateNS()
ns.register(servername, uri)

print(f"[Hospital Dept server_{current_server}] Started.")
daemon.requestLoop()