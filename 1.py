def spam1(a: int, b: int) -> dict:
    return {'result': a + b}

def spam2(a: int, b: int) -> dict:
    return {'result': a - b}

def spam3(a: int, b: int) -> dict:
    return {'result': a * b}




import logging

logging.basicConfig(filename='first.log',
                    filemode='a',
                    level=logging.WARNING,
                    format='%(asctime)s || %(levelname)s || %(message)s')
logging.warning('Error')
