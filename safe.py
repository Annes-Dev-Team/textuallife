def safe_int(obj):
    try:
        ew = int(obj)
        return ew
    except:
        return 0
