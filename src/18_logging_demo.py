import logging 

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logging.debug("x = 10")       # bị ẩn vì DEBUG (10) < INFO (20)
logging.info("Pipeline started")            # hiện
logging.warning("3 row have amount null") # hiện
logging.error("Not read file CSV")    # hiện
logging.critical("Disconnect database")    # hiện

try: 
    amount = "100"
    total = int(amount) + 50
    logging.info(f"Total amount calculated: {total}")
except Exception as e:
    logging.error(f"pipeline failed: {e}")
    
logging.info("pipeline finished")