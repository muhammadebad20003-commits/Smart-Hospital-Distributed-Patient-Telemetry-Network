# Smart Hospital Scenario: Doctor initiates a patient file through the approval chain
from __future__ import print_function
import Pyro4

obj = Pyro4.core.Proxy("PYRONAME:example.chainTopology.1")
print("Result =", obj.process(["patient_record"]))