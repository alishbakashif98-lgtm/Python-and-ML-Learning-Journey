import logging

## Configure logging settings

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler("app1.log"),
        logging.StreamHandler() ##Stream handler is one method that is responsible for putting all log 
                                ## information inside the particular file app1.log
    ]
)

logger=logging.getLogger("ArithmeticApp")

def add(a,b):
    result=a+b
    logger.debug(f"Adding {a}+{b}={result}")
    return result

def sub(a,b):
    result=a-b
    logger.debug(f"Subtracting {a}-{b}={result}")
    return result

def mul(a,b):
    result=a*b
    logger.debug(f"Multiplying {a}*{b}={result}")
    return result

def div(a,b):
    try:
        result=a/b
        logger.debug(f"Dividing {a}/{b}={result}")
        return result
    except ZeroDivisionError:
        logger.error("Division by zero error")
        return None


add(10,5)
sub(10,5)
mul(10,5)
div(10,0)


  ## When i was using logging.debug then root was printed but instead this if i use logger.debug ArithmeticApp
  ## will be root name