# recipideas
a catalog of favourite recipes


- the aim of this repository is to give cooking ideas in various situations (bbq, etc.) and to provide a list of recipes to pick from.

recipes are stored in the [open recipe format](https://github.com/techhat/openrecipeformat).


they can be validated against [shema.json](orf/schema.json) downloaded from https://github.com/techhat/openrecipeformat/blob/master/schema.json (see https://github.com/techhat/openrecipeformat/blob/master/doc/topics/tutorials/validating-recipe.rst)

## how to validate the recipes

```sh
20260523-12:09:07 graffy@graffy-ws2:~/private$ python3 -m venv .venv
20260523-12:40:07 graffy@graffy-ws2:~/private/recipideas.git$ source ./.venv/bin/activate
20260523-12:47:37 graffy@graffy-ws2:~/private/recipideas.git$ pip install -r requirements.txt 
20260523-15:02:07 graffy@graffy-ws2:~/private/recipideas.git$ python3 -m unittest test.test_recipes
✅ recipes/mains/saucisses-aux-choux.yaml is valid against the schema!
✅ recipes/starters/salade-harengs-pommes-de-terre.yaml is valid against the schema!
.
----------------------------------------------------------------------
Ran 1 test in 0.068s
```