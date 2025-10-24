# // Copyright 2025 Natalie Baker // Apache-2.0 // CC-BY 4.0 // #



import copy

# This is similar to the `functools.cache` decorator in that
# it hashes the args and caches the result. The different is
# that we also shallow copy the result. This gives us some
# safety with Build123D objects as otherwise operations could
# modify the cached object.
def copy_cache(function):
  store = {}
  def wrapper(*args):
    if args in store:
      return copy.copy(store[args])
    else:
      result = function(*args)
      store[args] = result
      return copy.copy(result)
  return wrapper