import os
from unittest import mock

import monitor

assert monitor.precisa_avisar(None, False)
assert not monitor.precisa_avisar(None, True)
assert monitor.precisa_avisar(True, False)
assert not monitor.precisa_avisar(False, False)

# se o Discord falhar, o status não é guardado
status = {}
with mock.patch.object(monitor, "checar", return_value=(False, "x")), mock.patch.object(monitor, "avisar", return_value=False):
    monitor.ciclo([{"nome": "a", "url": "u"}], status)
assert status == {}
print("OK")
