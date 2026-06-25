# Make the example of importlib.reload()

import message
import importlib

message.greet()

importlib.reload(message)
message.greet()