# Contrato de operaciones

Cada grupo usa la ruta `https://jsonplaceholder.typicode.com/{grupo}`.

| Operación | Método y ruta | Respuesta esperada |
|---|---|---|
| GET (todos) | `GET /{grupo}` | `200` con una lista |
| GET por ID | `GET /{grupo}/{id}` | `200` con un objeto |
| POST | `POST /{grupo}` | `201` con el objeto y un `id` nuevo |
| PUT | `PUT /{grupo}/{id}` | `200` con el objeto actualizado |
| DELETE | `DELETE /{grupo}/{id}` | `200` con `{}` |

Una respuesta es exitosa si su código está entre 200 y 299. Cualquier otro código se informa como error.

## Reglas de entrada

- **ID**: entero dentro del rango del grupo (ver tabla del README).
- **POST**: incluye los campos obligatorios. No se envía `id`.
- **PUT**: solo los campos que cambian.
- **Tipos**:
  - `userId`, `postId`, `albumId`: entero positivo.
  - `completed`: booleano (`true` o `false`).
  - Campos de texto: no vacíos.
  - `email`: formato `nombre@dominio.ext`.
  - `url`, `thumbnailUrl`: empiezan por `http://` o `https://`.
  - `website`: dominio, con o sin esquema.
  - `address` y `company` (en `users`): objetos con su estructura real. Las coordenadas `lat` y `lng` son números escritos como texto.

## Ejemplos JSON

### posts

```json
{"userId": 1, "title": "Título de la publicación", "body": "Contenido de la publicación"}
```

### comments

```json
{"postId": 1, "name": "Ana Pérez", "email": "ana@example.com", "body": "Comentario"}
```

### albums

```json
{"userId": 1, "title": "Álbum de prueba"}
```

### photos

```json
{
  "albumId": 1,
  "title": "Foto de prueba",
  "url": "https://via.placeholder.com/600/abc123",
  "thumbnailUrl": "https://via.placeholder.com/150/abc123"
}
```

### todos

```json
{"userId": 1, "title": "Preparar entrega", "completed": false}
```

### users

```json
{
  "name": "Leanne Graham",
  "username": "Bret",
  "email": "Sincere@april.biz",
  "address": {
    "street": "Kulas Light",
    "suite": "Apt. 556",
    "city": "Gwenborough",
    "zipcode": "92998-3874",
    "geo": {"lat": "-37.3159", "lng": "81.1496"}
  },
  "phone": "1-770-736-8031 x56442",
  "website": "hildegard.org",
  "company": {
    "name": "Romaguera-Crona",
    "catchPhrase": "Multi-layered client-server neural-net",
    "bs": "harness real-time e-markets"
  }
}
```

## Errores

| Situación | Mensaje |
|---|---|
| ID fuera de rango | `El ID de posts debe estar entre 1 y 100.` |
| ID no numérico | `El ID debe ser un número entero.` |
| Dato no válido | Mensaje según el campo, por ejemplo `email no tiene un formato válido` |
| Tiempo de espera | `Tiempo de espera agotado al consultar la API.` |
| Sin conexión | `No fue posible conectar con JSONPlaceholder. Revise su conexión a Internet.` |
| 404 | `No se encontró el recurso solicitado (HTTP 404).` |
| Otro código fuera de 2xx | `La API respondió con error HTTP <código>.` |
| JSON inválido | `La API devolvió JSON inválido.` |

JSONPlaceholder no guarda los cambios de POST, PUT ni DELETE.
