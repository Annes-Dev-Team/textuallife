import bundle,pickle,pprint

print("save data")
with open(bundle.get_resource("save.pkl"), "rb") as f:
    a = pickle.load(f)
    pprint.pprint(a, width=40, indent=4)
