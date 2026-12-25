# Smart Hospital Scenario: Patient Check-in Kiosk using Pyro4
import Pyro4

name = input("Enter patient name: ").strip()
server = Pyro4.Proxy("PYRONAME:server")
print(server.welcomeMessage(name))