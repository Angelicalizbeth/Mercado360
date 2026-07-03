from flask import Flask, render_template, request, redirect, url_for, session
import pymysql

# Inicializamos la aplicación de Flask
app = Flask(__name__)
app.secret_key = "mercado360_key"

# FUNCIÓN PARA CONECTAR A TU BASE DE DATOS EN XAMPP (sistema_negocios)
def obtener_conexion():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="", 
        database="sistema_negocios",  # Nombre exacto de tu archivo SQL
        cursorclass=pymysql.cursors.DictCursor
    )

# ==========================================
# 1. RUTAS PRINCIPALES (ACCESO Y LOGUEO)
# ==========================================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        password = request.form.get('password')
        
        conexion = obtener_conexion()
        try:
            with conexion.cursor() as cursor:
                sql = "SELECT * FROM usuarios WHERE usuario=%s AND password=%s"
                cursor.execute(sql, (usuario, password))
                usuario_encontrado = cursor.fetchone()
                
                if usuario_encontrado:
                    session['usuario'] = usuario_encontrado['usuario']
                    session['nombre'] = usuario_encontrado['nombre']
                    return redirect(url_for('dashboard'))
                else:
                    return "<script>alert('Usuario o contraseña incorrectos'); window.location='/login';</script>"
        except Exception as e:
            return f"Error en el servidor durante el login: {e}"
        finally:
            conexion.close()
            
    return render_template('login.html')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        nombre = request.form.get('nombre')
        usuario = request.form.get('usuario')
        password = request.form.get('password')
        
        conexion = obtener_conexion()
        try:
            with conexion.cursor() as cursor:
                sql = "INSERT INTO usuarios (nombre, usuario, password, rol) VALUES (%s, %s, %s, 'usuario')"
                cursor.execute(sql, (nombre, usuario, password))
                conexion.commit()
            return "<script>alert('¡Comercio registrado con éxito! Ya puedes iniciar sesión.'); window.location='/login';</script>"
        except Exception as e:
            return f"Error al registrar usuario: {e}"
        finally:
            conexion.close()
            
    return render_template('registro.html')

@app.route('/dashboard')
def dashboard():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))


# ==========================================
# 2. SECCIÓN: CARNICERÍA 
# ==========================================

@app.route('/carniceria')
def carniceria():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    return render_template('carniceria.html')

@app.route('/carniceria/registro', methods=['GET', 'POST'])
def formulario_carniceria():
    if 'usuario' not in session:
        return redirect(url_for('login'))
        
    if request.method == 'POST':
        cliente = request.form.get('cliente')
        telefono = request.form.get('telefono')
        tipo_carne = request.form.get('tipo_carne')
        kilos = request.form.get('kilos')
        precio = request.form.get('precio')
        observaciones = request.form.get('observaciones', '')
        fecha = request.form.get('fecha')
        
        conexion = obtener_conexion()
        try:
            with conexion.cursor() as cursor:
                sql = """INSERT INTO carniceria (cliente, telefono, tipo_carne, kilos, precio, observaciones, fecha) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                cursor.execute(sql, (cliente, telefono, tipo_carne, kilos, precio, observaciones, fecha))
                conexion.commit()
            return "<script>alert('Registro de Carnicería guardado con éxito'); window.location='/carniceria';</script>"
        except Exception as e:
            return f"Error al guardar en Carnicería: {e}"
        finally:
            conexion.close()
        
    return render_template('carniceria_registro.html')


# ==========================================
# 3. SECCIÓN: PAPELERÍA
# ==========================================

@app.route('/papeleria')
def papeleria():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    return render_template('papeleria.html')

@app.route('/papeleria/registro', methods=['GET', 'POST'])
def formulario_papeleria():
    if 'usuario' not in session:
        return redirect(url_for('login'))
        
    if request.method == 'POST':
        cliente = request.form.get('cliente')
        telefono = request.form.get('telefono')
        correo = request.form.get('correo', '')
        producto = request.form.get('producto')
        cantidad = request.form.get('cantidad')
        observaciones = request.form.get('observaciones', '')
        fecha = request.form.get('fecha')
        
        conexion = obtener_conexion()
        try:
            with conexion.cursor() as cursor:
                sql = """INSERT INTO papeleria (cliente, telefono, correo, producto, cantidad, observaciones, fecha) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                cursor.execute(sql, (cliente, telefono, correo, producto, cantidad, observaciones, fecha))
                conexion.commit()
            return "<script>alert('Registro de Papelería guardado con éxito'); window.location='/papeleria';</script>"
        except Exception as e:
            return f"Error al guardar en Papelería: {e}"
        finally:
            conexion.close()
        
    return render_template('papeleria_registro.html')


# ==========================================
# 4. SECCIÓN: MATERIAS PRIMAS
# ==========================================

@app.route('/materias_primas')
def materias_primas():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    return render_template('materias_primas.html')

@app.route('/materias_primas/registro', methods=['GET', 'POST'])
def formulario_materias():
    if 'usuario' not in session:
        return redirect(url_for('login'))
        
    if request.method == 'POST':
        cliente = request.form.get('cliente')
        telefono = request.form.get('telefono')
        producto = request.form.get('producto')
        cantidad = request.form.get('cantidad')
        unidad = request.form.get('unidad')
        observaciones = request.form.get('observaciones', '')
        fecha = request.form.get('fecha')
        
        conexion = obtener_conexion()
        try:
            with conexion.cursor() as cursor:
                sql = """INSERT INTO materias_primas (cliente, telefono, producto, cantidad, unidad, observaciones, fecha) 
                         VALUES (%s, %s, %s, %s, %s, %s, %s)"""
                cursor.execute(sql, (cliente, telefono, producto, cantidad, unidad, observaciones, fecha))
                conexion.commit()
            return "<script>alert('Registro de Materias Primas guardado con éxito'); window.location='/materias_primas';</script>"
        except Exception as e:
            return f"Error al guardar en Materias Primas: {e}"
        finally:
            conexion.close()
        
    return render_template('materias_primas_registro.html')


if __name__ == '__main__':
    app.run(debug=True)