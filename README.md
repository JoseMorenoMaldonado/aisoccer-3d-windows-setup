# Guía de instalación de AI Soccer 3D en Windows (Webots R2021a + Python 3.9)

Guía paso a paso para instalar y ejecutar **AI Soccer 3D (`aisoccer-3d`)** sobre **Webots R2021a** en Windows, incluyendo las dependencias y soluciones a los errores más comunes de Python, variables de entorno y licencia.

> **Nota de seguridad:** No subas tu archivo `config.json` real a repositorios públicos; contiene tu correo y firma criptográfica vinculada a la dirección MAC de tu equipo.

## Requisitos y descargas

| Componente | Versión requerida | Motivo técnico | Enlace oficial |
| :--- | :--- | :--- | :--- |
| **Webots** | **R2021a** | Versiones posteriores rompen compatibilidad con archivos `.proto` y plantillas Lua del estadio. | [Webots R2021a (`webots-R2021a_setup.exe`)](https://github.com/cyberbotics/webots/releases/tag/R2021a) |
| **Python** | **3.9.13 (64 bits)** | La librería `controller` de Webots R2021a requiere Python 3.9 (última versión 3.9 con instalador oficial para Windows). | [Página Python 3.9.13](https://www.python.org/downloads/release/python-3913/) · [Descarga directa 64 bits](https://www.python.org/ftp/python/3.9.13/python-3.9.13-amd64.exe) |
| **AI Soccer 3D** | **v1.1.1** (o `v1.1.0` / `v1.0`) | Paquete *Release Windows*. `v1.1.x` requiere licencia vinculada a MAC; `v1.0` no exige licencia. | [Releases de `aisoccer-3d`](https://github.com/aisoccer/aisoccer-3d/releases) |

## 1. Instalar Python 3.9.13 y evitar conflictos de versión

1. Instala **Python 3.9.13 (64 bits)** desde el ejecutable clásico `python-3.9.13-amd64.exe` y marca **Add Python 3.9 to PATH** antes de pulsar **Install Now**.
   - *Si usas **Python Install Manager**:* ejecuta `py install 3.9` y obtén la ruta real del ejecutable con `py -3.9 -c "import sys; print(sys.executable)"` (normalmente `C:\Users\%USERNAME%\AppData\Local\Python\pythoncore-3.9-64\python.exe`).
2. Si instalaste el ejecutable clásico, abre **Configuración > Aplicaciones > Configuración avanzada de aplicaciones > Alias de ejecución de aplicaciones** y desactiva (`Off`) los interruptores de **`python.exe`** y **`python3.exe`** (y `Python (default)` si aparece el administrador de Python) para que Windows no desvíe el comando a Microsoft Store ni a otra versión.

## 2. Instalar Webots R2021a y descomprimir AI Soccer 3D

1. Ejecuta `webots-R2021a_setup.exe` y anota la ruta de instalación (por defecto `C:\Users\%USERNAME%\AppData\Local\Programs\Webots` o `C:\Program Files\Webots`).
2. Descarga el `.zip` de **AI Soccer 3D** para Windows (`v1.1.1`, `v1.1.0` o `v1.0`) y extráelo en una ruta sin tildes ni caracteres especiales, por ejemplo `C:\Users\%USERNAME%\Downloads\aisoccer-3d`.

## 3. Configurar variables de entorno del sistema

Abre el menú Inicio, busca **Editar las variables de entorno del sistema > Variables de entorno...** y configura en el panel inferior (**Variables del sistema**):

- **`WEBOTS_HOME`**: ruta raíz de Webots (sin barra final), por ejemplo:
  ```text
  C:\Users\%USERNAME%\AppData\Local\Programs\Webots
  ```
- **`PYTHONPATH`**:
  ```text
  C:\Users\%USERNAME%\AppData\Local\Programs\Webots\lib\controller\python39
  ```
  *(Usar la ruta completa evita fallos si Windows no expande `%WEBOTS_HOME%` en algún intérprete).*
- **`Path`** (agregar estas rutas y moverlas arriba si existen otras versiones de Python):
  - Carpeta de Python 3.9 (ej. `...\Python\Python39\` o `...\Python\pythoncore-3.9-64\`)
  - Carpeta `Scripts` de Python 3.9
  - `%WEBOTS_HOME%\lib\controller` *(necesaria para cargar `Controller.dll`)*

Confirma con **Aceptar** en todas las ventanas.

## 4. Instalar dependencias y verificar el entorno

Cierra cualquier consola abierta, abre una ventana **nueva** de **CMD** dentro de este repositorio y ejecuta:

```cmd
python -m pip install -r requirements.txt
python verify_env.py
```

La salida debe terminar en `ENTORNO_OK` y mostrar:
- Python `3.9.13`
- Ruta de `controller.py` dentro de `Webots\lib\controller\python39\`
- Carga sin errores de `six`, `numpy` y `scipy` (requeridos por `participant.py`/`pynput` y `player_rulebasedC`)

## 5. Vincular Python 3.9 en Webots R2021a

1. Abre **Webots R2021a** y ve a **Tools > Preferences > General**.
2. En **Python command**, pega la ruta completa al `python.exe` de Python 3.9 que imprimió `verify_env.py` y pulsa **OK**.
3. Ve a **File > Open World...** y abre `worlds\aisoccer.wbt` dentro de tu carpeta de `aisoccer-3d`.

## 6. Activación de licencia (`v1.1.0` / `v1.1.1`)

1. Al abrir `aisoccer.wbt` por primera vez, el estadio mostrará la dirección MAC detectada:
   ```text
   Your mac address is "xx:xx:xx:xx:xx:xx"
   ```
2. Envía esa dirección MAC exacta junto con tu correo electrónico a los organizadores del torneo o tutores para recibir tu firma (`signature`).
3. Abre `config.json` en la raíz de `aisoccer-3d` y completa el bloque `"license"` respetando mayúsculas/minúsculas exactas del correo y sin espacios ni saltos de línea adicionales:
   ```json
   "license": {
     "email": "correo@dominio.com",
     "signature": ""
   }
   ```
4. Guarda con **Ctrl + S**, vuelve a Webots y presiona **Ctrl + Shift + R** (**File > Reload World**).

Si todo es correcto, desaparecerán los mensajes de licencia y la consola inferior mostrará el arranque de `supervisor` y los controladores `soccer_robot` sin errores (`[0.00] Game has begun`).

## Solución rápida de problemas frecuentes

| Síntoma | Causa probable | Solución |
| :--- | :--- | :--- |
| `Python was not found` o abre Microsoft Store | Alias de ejecución activos | Apaga `python.exe` y `python3.exe` en **Alias de ejecución de aplicaciones**. |
| `No module named 'controller'` | `PYTHONPATH` mal configurada o consola antigua | Verifica la ruta exacta a `lib\controller\python39` y abre una **CMD nueva**. |
| `No module named 'six'` / `'scipy'` | Dependencias faltantes | Ejecuta `python -m pip install six numpy scipy` con el mismo Python 3.9 que usa Webots. |
| `Invalid or Expired License.` con clave recién emitida | Reloj desfasado (frecuente en dual-boot Windows/Ubuntu) | Ve a **Configuración > Hora e idioma > Fecha y hora** y pulsa **Sincronizar ahora**. |
| `Invalid or Expired License.` tras cambiar de red o PC | Licencia ligada a otra MAC o correo con distinta capitalización | Verifica tu adaptador activo con `getmac /v /fo list`, desactiva direcciones aleatorias de Wi-Fi y valida el correo exacto registrado. |
| `config.json` no se reconoce pese a verse correcto | Codificación UTF-8 con BOM o espacios ocultos | Guarda en UTF-8 sin BOM y confirma que `"signature"` conserve sus `=` finales sin espacios. |

## Recursos

- Video tutorial: añade aquí el enlace o archivo dentro de `media/`.