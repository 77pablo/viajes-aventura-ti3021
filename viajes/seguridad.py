import re,bcrypt
class Seguridad:
 @staticmethod
 def validar_email(email):
  if not re.fullmatch(r"[^\\s@]+@[^\\s@]+\\.[^\\s@]+",email or ""): raise ValueError("Correo inválido")
 @staticmethod
 def hash_password(password):
  if len(password)<10 or not re.search(r"[A-Z]",password) or not re.search(r"[a-z]",password) or not re.search(r"\\d",password): raise ValueError("Contraseña: mínimo 10 caracteres, mayúscula, minúscula y número")
  return bcrypt.hashpw(password.encode(),bcrypt.gensalt()).decode()
 @staticmethod
 def verificar_password(password,hashed):
  try: return bcrypt.checkpw(password.encode(),hashed.encode())
  except (ValueError,TypeError): return False
