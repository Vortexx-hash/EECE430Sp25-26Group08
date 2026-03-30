# Player List Docker Setup

This repository contains the Assignment 4 Django CRUD project for managing a `VoleyPlayerLlist` with:

- `id`
- `name`
- `dateJoined`
- `position`
- `salaryPayment`
- `contactPerson`

The Dockerized Django app lives in:

`Django simple project/website/website_fixed`

## Build the image

```powershell
docker build -t player-list-app "Django simple project/website/website_fixed"
```

## Run the container

```powershell
docker run --name player-list-container -p 8000:8000 player-list-app
```

Then open:

`http://localhost:8000/`

The container startup script automatically applies Django migrations before launching the server.
