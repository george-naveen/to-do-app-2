



def service_add_task(tittle, details, final_data, time):
    fields = (tittle, details, final_data, time)

    for field in fields:
        if field is None or not str(field).strip():
            return 0

    return  1

