async function loadTelemetry(url) {
  const response = await fetch(url);
  const { instance } = await WebAssembly.instantiate(
    await response.arrayBuffer(),
    {}
  );

  return instance.exports;
}

const wasm = await loadTelemetry("./telemetry.wasm");

wasm.set_player(128.5, 64.0, 12.0);
console.log({
  x: wasm.get_x(),
  y: wasm.get_y(),
  radius: wasm.get_radius()
});
