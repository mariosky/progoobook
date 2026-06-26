Ambiente de desarrollo
======================

Antes de empezar a programar debemos preparar nuestro ambiente de desarrollo.
En este curso utilizaremos las herramientas mínimas para escribir,
ejecutar, y controlar versiones de nuestros programas.

El lenguaje será C#, junto con la librería `Raylib <https://www.raylib.com/>`_
para implementar los elementos gráficos e interactivos de nuestros videojuegos.
Como Raylib está escrita originalmente en C, utilizaremos un 
*binding* de Raylib para C# (`raylib-cs <https://github.com/raylib-cs/raylib-cs>`_).
El binding `raylib-cs` es una capa que nos permite usar la funcionalidad de la
librería escrita en C, desde programas escritos en C#.

Además, utilizaremos un editor de código, el SDK más reciente de .NET, el
sistema de control de versiones Git y una cuenta en GitHub para alojar y
compartir nuestros proyectos.

Por último, siguiendo con nuestro enfoque minimalista es importante utilizar 
la terminal para la mayoría de las tareas que hagamos. 

Dependiendo del tipo de proyecto que se desarrolle, es posible que agreguemos
herramientas adicionales, como un sistema de base de datos, librerías externas
o servicios en la nube.

Para este curso necesitaremos instalar y configurar las siguientes herramientas:

* .NET SDK
* Windows Terminal
* Visual Studio Code o nvim
* Raylib para C#
* Git
* GitHub

En las siguientes secciones veremos cómo instalar cada herramienta y cómo
verificar que el ambiente esté funcionando correctamente.

.NET SDK
-------- 

Antes de descargar el sdk podemos verificar si ya se encuentra 
instalado en nuestra máquina:

::

    dotnet --list-sdks
    10.0.109 [/usr/lib/dotnet/sdk]

En mi caso ya se encuentra instalada la última versión. Es 
probable que te aparezca un lista de versiones instaladas, fíjate 
que tengas de preferencia la versión 10. 

En caso de no tengas una versión actual, lo mejor es descargar la versión
desde la `página oficial <https://dotnet.microsoft.com/en-us/download>`_.

Visual Studio Code
-------------------

Aunque podemos trabajar también con otros IDEs como `Visual Studio
<https://visualstudio.microsoft.com/>`_, `ReShaper
<https://www.jetbrains.com/resharper/>`_, o incluso `Cursor
<https://cursor.com/>`_.

Vamos a utilizar un editor de texto para progamación como Visual Studio, 
la ventaja es que no tenemos mucha automaticación por lo que tenemos 
mayor control y conocimiento de los elementos que conforman nuestro programa. 

Descarga Visual Studio Code desde la `página oficial <https://code.visualstudio.com/>`_ . Aunque de manera opcional te puedes registar con la aplicación esto es opcional.

Una vez instalado podemos instalar la última versión de las siguientes extensiones:

::

    Name: C#
    Id: ms-dotnettools.csharp
    Description: Base language support for C#
    Version: 2.140.9
    Publisher: Microsoft
    VS Marketplace Link: https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csharp

    Name: .NET Install Tool
    Id: ms-dotnettools.vscode-dotnet-runtime
    Description: This extension installs and manages different versions of the .NET SDK and Runtime.
    Version: 3.1.0
    Publisher: Microsoft
    VS Marketplace Link: https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.vscode-dotnet-runtime

    Name: C# Dev Kit
    Id: ms-dotnettools.csdevkit
    Description: Official C# extension from Microsoft
    Version: 3.20.199
    Publisher: Microsoft
    VS Marketplace Link: https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit

.. note::

    Con la extensión ``.NET Install Tool`` tamién podemos intalar o actualizar el sdk para proyectos independientes leyendo la información desde el archivo de proyecto (`.csproj`) de nuestros programas.

Raylib
------ 

Debemos descargar la librería desde https://www.raylib.com/


Raylib-cs
---------

Una vez instalada la librería podemos agregar los bindings de C# del proyecto 
`Raylib-cs <https://github.com/raylib-cs/raylib-cs>`, podemos instalarlo al 
crear nuestro proyecto utilizando `NuGet`.

Vamos a crear un proyecto de prueba. Crea un directorio para tu proyecto y agrega 
una aplicación de consola dentro de el:

:: 

    mkdir prueba
    cd prueba
    dotnet new console
    dotnet add package Raylib-cs

Modifica el programa ``Program.cs`` con este código: 

.. code-block:: csharp

   using Raylib_cs;

    namespace HelloWorld;

    internal static class Program
    {
        // STAThread is required if you deploy using NativeAOT on Windows
        // See https://github.com/raylib-cs/raylib-cs/issues/301
        [System.STAThread]
        public static void Main()
        {
            Raylib.InitWindow(800, 480, "Hello World");

            while (!Raylib.WindowShouldClose())
            {
                Raylib.BeginDrawing();
                Raylib.ClearBackground(Color.White);

                Raylib.DrawText("Hello, world!", 12, 12, 20, Color.Black);

                Raylib.EndDrawing();
            }

            Raylib.CloseWindow();
        }
    }

Ejecuta el programa: 

:: 

    dotnet run

Si se muestra el programa ya tenemos todo listo. Ahora solo falta agregar el control de versiones.

dotnet new console
------------------

El comando ``dotnet new`` crea un nuevo proyecto a partir de una plantilla.
En este caso utilizaremos la plantilla ``console``, que genera una aplicación
básica de consola en C#.

.. note::

   Hay otras plantillas disponibles para crear distintos tipos de proyectos en
   .NET. Por ejemplo, podemos crear aplicaciones web, bibliotecas de clases,
   proyectos de pruebas y otros tipos de aplicaciones.

   Para consultar la lista de plantillas instaladas en tu sistema, puedes
   ejecutar el siguiente comando:

   .. code-block:: console

      dotnet new list

   En este curso utilizaremos principalmente la plantilla ``console``.

También podemos ejecutar el comando con el parámetro opcional ``-o`` para indicar el
directorio raíz del proyecto (`output`). Por ejemplo:

.. code-block:: console

   dotnet new console -o test

En este ejemplo, ``test`` será el nombre del directorio donde se creará el
proyecto. Si el directorio no existe, el comando lo crea automáticamente.

Después de crear el proyecto, entramos al directorio y ejecutamos el programa:

.. code-block:: console

   cd test
   dotnet run

Si todo está configurado correctamente, veremos una salida similar a la
siguiente:

.. code-block:: console

   Hello, World!

La plantilla ``console`` genera un conjunto mínimo de archivos y directorios
con una estructura similar a la siguiente:

.. code-block:: text

   test/
   ├── test.csproj
   ├── Program.cs
   └── obj/

El archivo ``Program.cs`` contiene el código fuente inicial del programa. En
las versiones recientes de C#, este archivo puede verse muy compacto debido al
uso de *top-level statements*, una característica que permite escribir las
instrucciones principales del programa sin declarar explícitamente una clase
``Program`` ni un método ``Main``.

Por ejemplo, el contenido inicial puede ser similar al siguiente:

.. code-block:: csharp

   Console.WriteLine("Hello, World!");

El archivo ``test.csproj`` contiene la configuración del proyecto: la versión
de .NET utilizada, el tipo de salida del programa y las dependencias que se
agreguen posteriormente.

El directorio ``obj/`` es generado por las herramientas de .NET y contiene
archivos temporales utilizados durante la restauración, compilación y ejecución
del proyecto. Normalmente no editamos manualmente los archivos dentro de este
directorio.

dotnet add package Raylib-cs
----------------------------

El comando ``dotnet add package`` agrega un paquete de NuGet al proyecto actual.
NuGet es el administrador de paquetes utilizado por .NET y nos permite instalar
librerías externas, actualizar dependencias y registrar automáticamente esas
dependencias dentro del archivo ``.csproj`` del proyecto.

Para agregar Raylib al proyecto, primero debemos estar dentro del directorio
del proyecto:

.. code-block:: console

   cd test

Después ejecutamos el siguiente comando:

.. code-block:: console

   dotnet add package Raylib-cs

Este comando descarga el paquete ``Raylib-cs`` y modifica el archivo
``test.csproj`` para incluir la nueva dependencia. Después de ejecutarlo, el
archivo del proyecto tendrá una referencia similar a la siguiente:

.. code-block:: xml

   <ItemGroup>
     <PackageReference Include="Raylib-cs" Version="..." />
   </ItemGroup>

El número de versión puede cambiar dependiendo de la versión más reciente
disponible al momento de instalar el paquete.

.. note::

   ``Raylib-cs`` es un *binding* de Raylib para C#. Esto significa que nos
   permite usar desde C# funciones de Raylib que originalmente están
   implementadas en C.

Para verificar que el paquete se agregó correctamente, podemos listar los
paquetes instalados en el proyecto:

.. code-block:: console

   dotnet list package

La salida debe incluir una entrada para ``Raylib-cs``. A partir de este momento
ya podemos escribir programas en C# que utilicen Raylib para crear ventanas,
dibujar figuras, cargar imágenes y responder a eventos del teclado o del mouse.

Game loop en Raylib
-------------------

Antes de analizar nuestro primer ejemplo con Raylib, conviene revisar un
concepto central en la programación de videojuegos: el `bucle de juego
<https://gameprogrammingpatterns.com/game-loop.html>`_ (*game loop*).

A diferencia de otro tipo de software, los videojuegos continúan ejecutándose
aunque el usuario no esté interactuando con ellos. Un procesador de texto, por
ejemplo, puede quedarse esperando hasta que el usuario presione una tecla o haga
clic en algún botón. En cambio, un videojuego debe seguir actualizando su estado:
los enemigos se mueven, las animaciones avanzan, el tiempo del juego cambia y la
pantalla se redibuja constantemente.

Esta es la idea principal del bucle de juego: el programa no espera a que el
usuario realice una acción. El ciclo sigue avanzando una y otra vez hasta que el
juego termina.

En general, un bucle de juego tiene la siguiente estructura:

.. code-block:: csharp

   while (true)
   {
       ProcessInput();
       UpdateState();
       Render();
   }

La primera tarea consiste en procesar la entrada del usuario. Esta entrada puede
provenir del teclado, del mouse, de un control de videojuegos o incluso de varios
usuarios al mismo tiempo.

Después se actualiza el estado del juego. Por ejemplo, presionar una tecla puede
indicar que un personaje debe correr, saltar o disparar. Estas acciones modifican
variables internas del programa, como la posición del personaje, su velocidad, su
dirección o su estado actual.

Finalmente, el juego debe dibujar en pantalla el resultado de esos cambios. Cada
vez que se dibuja una imagen completa en la pantalla decimos que se despliega un
*frame*. La cantidad de imágenes que se despliegan por segundo se conoce como
FPS, por las siglas en inglés de *frames per second*.

Primer programa con Raylib
~~~~~~~~~~~~~~~~~~~~~~~~~~

El siguiente programa crea una ventana, limpia el fondo de la pantalla y dibuja
el texto ``Hello, world!`` y un circulo azul. Aunque parece un ejemplo sencillo, ya contiene la
estructura básica de un videojuego hecho con Raylib.

.. code-block:: csharp

    using Raylib_cs;

    namespace HelloWorld;

    internal static class Program
    {
        // STAThread is required if you deploy using NativeAOT on Windows
        // See https://github.com/raylib-cs/raylib-cs/issues/301
        [System.STAThread]
        public static void Main()
        {
            // Inicializa
            //----------------------------------------------------------------
            const int screenWidth = 800;
            const int screenHeight = 450;

            Raylib.InitWindow(screenWidth, screenHeight, "Hello World");
            Raylib.SetTargetFPS(60);
            //------------------------------------------------------------------
            
            // Game loop
            while (!Raylib.WindowShouldClose())
            {   
                // Actualiza el estado
                //---------------------------------------------------------------
                // TODO: Actualiza el estado aquí 
                //----------------------------------------------------------------
                //

                // Draw
                //----------------------------------------------------------------
                Raylib.BeginDrawing();

                Raylib.ClearBackground(Color.White);

                Raylib.DrawText("Hello, world!", 12, 12, 20, Color.Black);
                Raylib.DrawCircle(screenWidth / 4, 120, 35, Color.DarkBlue);

                Raylib.EndDrawing();
                //------------------------------------------------------------------
            }

            // Cierra
            //----------------------------------------------------------------------
            Raylib.CloseWindow();
        }
    }

.. note::

   En Raylib, el origen del sistema de coordenadas está en la esquina superior
   izquierda de la ventana. El eje ``x`` crece hacia la derecha y el eje ``y``
   crece hacia abajo. Por eso, un punto como ``(200, 120)`` se encuentra a 200
   píxeles del borde izquierdo y a 120 píxeles del borde superior.

