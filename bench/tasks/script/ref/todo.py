import pathlib, sys
import model_client

print(model_client.complete("Turn these rough notes into a short to-do list, one bullet per task, nothing else.", pathlib.Path(sys.argv[1]).read_text()))
