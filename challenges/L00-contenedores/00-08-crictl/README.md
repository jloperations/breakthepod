# 00-08 · Precargar una imagen en un nodo

## Contexto
Los nodos de Kubernetes no usan `docker`: ejecutan los contenedores con **containerd** y se manejan con la herramienta `crictl`. En este laboratorio, cada nodo es a su vez un contenedor de Docker, así que `crictl` se ejecuta *dentro* de él.

## Situación
La imagen `localhost:5001/lab/crictl-demo:1` está en el registry local, pero el nodo `k8slab-worker` todavía no la tiene descargada.

## Qué tienes que conseguir
- Que `k8slab-worker` tenga la imagen `lab/crictl-demo` en su almacén de containerd.
- Hacerlo con `crictl`, no con `docker pull` en tu máquina.

## Dónde trabajar
Entra con `docker exec k8slab-worker …`. Con `crictl images` ves lo que hay en el nodo.
