# PARCIAL_1

![Profiling](profiling.png)


Este proyecto consiste en la implementación de una playlist utilizando una lista doblemente enlazada no circular. La estructura base se construyó a partir de las clases Node y DoublyLinkedList, sobre las cuales se desarrolló la lógica necesaria para simular el comportamiento de un reproductor de música. Cada nodo contiene un diccionario con la información de una canción, incluyendo nombre, artista y álbum, lo que permite manejar los datos de forma organizada y consistente.

Para poblar la playlist, se implementó un proceso iterativo que genera 100 canciones de forma dinámica. En lugar de ingresar los datos manualmente, se utilizó un ciclo que crea cada canción y la inserta en la lista enlazada, cumpliendo con el requisito de que la carga de datos sea iterativa. Esto permite escalar fácilmente la cantidad de elementos y mantiene el código limpio y reutilizable. Durante este proceso se utilizó un método dedicado para agregar canciones al final de la lista, asegurando que la estructura se mantenga correctamente enlazada en ambos sentidos.

La playlist permite reproducir canciones, avanzar a la siguiente y regresar a la anterior respetando los límites de la lista, es decir, no es circular. Además, se implementó una funcionalidad de shuffle que altera el orden de reproducción sin modificar la estructura original de la lista. Para esto, se recorre la lista y se almacenan los nodos en una lista auxiliar, la cual luego se mezcla utilizando random.shuffle. A partir de esta lista mezclada, se navega utilizando un índice, lo que permite activar y desactivar el modo shuffle sin perder la referencia de la playlist original.

Durante el profiling se midió tanto el tiempo de ejecución como el uso de memoria al cargar las 100 canciones en la playlist. Para el tiempo se utilizó la librería time, mientras que para la memoria se utilizó el decorador @profile de memory_profiler. El resultado mostró que el tiempo de ejecución fue muy bajo, lo cual es esperado dado que las operaciones de inserción en la lista son eficientes. 


El análisis de complejidad indica que la carga de la playlist tiene un comportamiento O(n), ya que se recorre la lista de canciones una sola vez para insertarlas. De igual forma, las operaciones de navegación como next y previous tienen complejidad O(1), ya que solo implican moverse entre nodos adyacentes. En el caso del shuffle, la complejidad principal proviene de recorrer la lista para generar el arreglo auxiliar y luego mezclarlo, lo cual también es O(n).


En general, el proyecto demuestra cómo una estructura de datos como la lista doblemente enlazada puede ser utilizada para resolver un problema práctico, manteniendo eficiencia en tiempo y espacio. 

