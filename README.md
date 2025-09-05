# The Farmer was Replaced

[The Farmer was Replaced](https://store.steampowered.com/app/2060160/The_Farmer_Was_Replaced/) is a farming game in where you program a drone to do everything

## Limitations

It uses a very python-like language, to the point that python LSPs work with it, but many features are missing, like modules, classes, and type hints.
For example, I had to use code like

```python
arr = []
for a in range(10): # could not use _ for the name, either
	arr.append(None)
```

instead of

```python
arr = [None] * 10
```
