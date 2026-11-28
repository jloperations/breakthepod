# 04-03 · Alias a un servicio externo

## Contexto
Un Service de tipo **ExternalName** no reparte tráfico ni tiene endpoints: solo devuelve un registro DNS (CNAME) a otro nombre. Sirve para que el código de la app use un nombre interno estable aunque el sistema real viva fuera del clúster.

## Situación
La app llama a `legacy` dentro del clúster, pero ese sistema vive fuera, en `legacy.example.internal`.

## Qué tienes que conseguir
En `c0403`, un Service llamado `legacy` de tipo **ExternalName** que apunte a `legacy.example.internal`.

## Dónde trabajar
`kubectl -n c0403 create service externalname --help`.
