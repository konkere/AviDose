# AviDose

Simple bird medication tracking web service.

## Features

- Dynamic bird columns
- Dynamic medication lists
- Global medication section
- Two-color medication markers
- Lightweight FastAPI backend
- Docker support
- Multi-arch builds
- YAML configuration

## Port

Default port:

33349

## Run with Docker

```bash
docker run -d \
  --name avidose \
  -p 33349:33349 \
  -v $(pwd)/birds.yaml:/app/birds.yaml:ro \
  ghcr.io/konkere/avidose:latest
```

## Colors

Supported colors:
```
white
red
yellow
green
blue
orange
purple
black
pink
cyan
magenta
lime
gray
brown
```
You can also use any CSS-compatible color:
```
color: dodgerblue
```
Single-color example:
```
color: red
```
Two-color example:
```
color: red/yellow
```

## P.S.

Навайбкожено для личного удобства. Вдруг кому ещё пригодится. Цвета использую, чтобы шприцы помечать разными изолентами. А эта штука для планшета, который висит на холодильнике.