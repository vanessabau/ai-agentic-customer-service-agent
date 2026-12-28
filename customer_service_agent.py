from __futurer__ import annotations
import json
from dotenv import load_dotenv
from openai import OpenAI
import re, io, sys, traceback, json
from typing import Any, Dict, Optional
from tinydb import Query, where

import utils
import inv_utils

load_dotenv()
client = OpenAI()

# Generate tables using helper functions in inv_utils, then preview first few rows
db, inventory_tbl, transactions_tbl = inv_utils.seed_db()

