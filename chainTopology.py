# Smart Hospital Scenario: Circular department approval chain (Triage -> Lab -> Pharmacy)
import Pyro4

@Pyro4.expose
class Chain(object):
    def __init__(self, name, current_server):
        self.name = name
        self.current_serverName = current_server
        self.current_server = None

    def process(self, message):
        if self.current_server is None:
            self.current_server = Pyro4.core.Proxy(
                "PYRONAME:example.chainTopology." + self.current_serverName
            )
        if self.name in message:
            print(f"[Dept {self.name}] Back at {self.name}; the approval chain is closed!")
            return ["complete at " + self.name]
        else:
            print(f"[Dept {self.name}] Forwarding patient file to Dept {self.current_serverName}")
            message.append(self.name)
            result = self.current_server.process(message)
            result.insert(0, "passed on from " + self.name)
            return result