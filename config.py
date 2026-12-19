"""
Application configuration.
Do not put real database passwords in source control.
Set environment variables before connecting to Oracle.
"""
import os

ORACLE_USER = os.getenv("ORACLE_USER", "SCOTT")
ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD", "YOUR_SCOTT_PASSWORD")
ORACLE_DSN = os.getenv("ORACLE_DSN", "localhost:1521/XEPDB1")
