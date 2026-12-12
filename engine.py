import re


def run(data):
    message = data['transcript'].lower()
    slots = list(data['slots'])
    time = re.search(r'\b(\d{1,2}):(\d\d)\b', message)
    intent = 'Clarify request'
    reply = 'Say book with a 24-hour time, or ask for staff.'
    if 'staff' in message or 'human' in message:
        intent, reply = 'Transfer requested', 'I will flag this for staff.'
    elif 'book' in message and time:
        slot = f'{int(time[1]):02}:{time[2]}'
        if slot in slots:
            slots.remove(slot)
            intent, reply = 'Slot held', f'Holding {slot} for this demo.'
        else:
            intent, reply = 'Unavailable', 'Choose another time.'
    return dict(summary=intent, metrics={'Available slots':len(slots)},
                details=dict(reply=reply, remaining=slots))
