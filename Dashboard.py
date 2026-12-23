import os
import json
import time
import hashlib
import logging
import requests
from flask import Flask, render_template, redirect, url_for, jsonify
from cryptography.fernet import Fernet
from zk_utils import setup_zokrates, generate_proof, verify_proof, register_proof_result
