import { compilePack } from "@foundryvtt/foundryvtt-cli";
import fs from "fs";
for (const p of ["asas-de-cera", "reflexos-no-espelho", "o-som-da-chuva", "a-casa-sempre-ganha", "fogo-trocado", "ultimo-lugar-a-mesa"]) {
  if (!fs.existsSync(`src/packs/${p}`)) continue;
  fs.rmSync(`packs/${p}`, { recursive: true, force: true });
  await compilePack(`src/packs/${p}`, `packs/${p}`, { log: true });
}
