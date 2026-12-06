this is a program that generates aggressive slither.io tornados.

run this command to execute it : 
emcc telemetry.c \
  -O3 \
  -s STANDALONE_WASM \
  -s EXPORTED_FUNCTIONS='["_set_player","_get_x","_get_y","_get_radius"]' \
  -o telemetry.wasm
