// Appsis360 · Worker de la web
// - Sirve la web estática de /public.
// - POST /api/ideas: recibe el formulario de propuestas y lo envía por email al titular.
//
// Configuración en Cloudflare (Workers & Pages → appsis360-web → Settings → Variables and Secrets):
//   DESTINO  (tipo Secret): tu email, verificado en Email Routing → Destination addresses.
import { EmailMessage } from "cloudflare:email";

const APPS = {
  general: "Appsis360 en general / app nueva",
  statbench360: "StatBench360",
  cupplan360: "CupPlan360",
  pitchplan360: "PitchPlan360",
  time360: "Time360",
  shoplist360: "ShopList360",
  nextstop360: "NextStop360",
  secretgift360: "SecretGift360",
  paylist360: "PayList360",
  sporttext360: "SportText360",
  sofaclub360: "SofaClub360",
};
const TIPOS = { idea: "Idea o mejora", fallo: "Algo no funciona", nueva: "App nueva" };
const ORIGENES = /^https:\/\/((www\.)?appsis360\.com|[\w-]+\.gerard-pasan\.workers\.dev)$|^http:\/\/localhost(:\d+)?$/;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === "/api/ideas") {
      if (request.method !== "POST") return new Response("Método no permitido", { status: 405, headers: { Allow: "POST" } });
      return enviarIdea(request, env);
    }
    return env.ASSETS.fetch(request);
  },
};

async function enviarIdea(request, env) {
  const quiereJson = (request.headers.get("Accept") || "").includes("application/json");
  const responder = (ok, error, status) =>
    quiereJson
      ? Response.json(ok ? { ok: true } : { ok: false, error }, { status: ok ? 200 : status || 400 })
      : Response.redirect(new URL(ok ? "/ideas?enviado=1" : "/ideas?error=1", request.url), 303);

  // Límite por persona: 5 envíos por minuto (configurado en wrangler.jsonc → ratelimits)
  if (env.LIMITE_IDEAS) {
    const ip = request.headers.get("CF-Connecting-IP") || "desconocida";
    const { success } = await env.LIMITE_IDEAS.limit({ key: ip });
    if (!success) return responder(false, "Has enviado varias propuestas seguidas. Espera un minuto.", 429);
  }

  const origen = request.headers.get("Origin");
  if (origen && !ORIGENES.test(origen)) return responder(false, "Origen no permitido.", 403);

  const tipoContenido = request.headers.get("Content-Type") || "";
  if (!/^(multipart\/form-data|application\/x-www-form-urlencoded)/i.test(tipoContenido)) return responder(false, "Formulario no válido.", 415);
  if (Number(request.headers.get("Content-Length") || 0) > 20000) return responder(false, "La propuesta es demasiado larga.", 413);

  let datos;
  try {
    datos = await request.formData();
  } catch {
    return responder(false, "Formulario no válido.");
  }
  const campo = (k, max) => String(datos.get(k) || "").replace(/\r\n?/g, "\n").trim().slice(0, max);

  // Antispam: campo oculto vacío y al menos 3 segundos rellenando el formulario.
  // A los bots se les responde "ok" para no darles pistas.
  const t = Number(datos.get("t"));
  if (campo("web", 200) || (t && Date.now() - t < 3000)) return responder(true);

  const mensaje = campo("mensaje", 3000);
  const nombre = campo("nombre", 80).replace(/\n/g, " ");
  const email = campo("email", 120).replace(/\s/g, "");
  const app = APPS[campo("app", 40)] ? campo("app", 40) : "general";
  const tipo = TIPOS[campo("tipo", 20)] ? campo("tipo", 20) : "idea";

  if (mensaje.length < 10) return responder(false, "Escribe tu propuesta (al menos 10 caracteres).");
  if (email && !/^[^@\s"<>]+@[^@\s"<>]+\.[^@\s"<>]+$/.test(email)) return responder(false, "Revisa el email o déjalo vacío.");
  if (!datos.get("acepto")) return responder(false, "Marca la casilla de la política de privacidad.");
  if (!env.DESTINO || !env.MAIL) return responder(false, "El formulario aún no está configurado. Inténtalo más tarde.", 503);

  const remitente = env.REMITENTE || "ideas@appsis360.com";
  const asunto = `[${APPS[app]}] ${TIPOS[tipo]}${nombre ? " · " + nombre : ""}`;
  const cuerpo = [
    `App: ${APPS[app]}`,
    `Tipo: ${TIPOS[tipo]}`,
    `Nombre: ${nombre || "(no indicado)"}`,
    `Email: ${email || "(no indicado)"}`,
    `Fecha: ${new Date().toLocaleString("es-ES", { timeZone: "Europe/Madrid" })}`,
    `Navegador: ${(request.headers.get("User-Agent") || "").slice(0, 200)}`,
    "",
    "Propuesta:",
    mensaje,
    "",
    "—",
    "Enviado desde el formulario de https://appsis360.com/ideas",
  ].join("\n");

  const raw = mime({ de: `Ideas Appsis360 <${remitente}>`, para: env.DESTINO, responderA: email, asunto, cuerpo, dominio: remitente.split("@")[1] });
  try {
    await env.MAIL.send(new EmailMessage(remitente, env.DESTINO, raw));
  } catch (e) {
    console.error("Error al enviar la idea:", e && e.message);
    return responder(false, "No se ha podido enviar. Inténtalo de nuevo en un rato.", 502);
  }
  return responder(true);
}

// Mensaje de texto plano en UTF-8, con cabeceras codificadas para acentos y emojis.
function mime({ de, para, responderA, asunto, cuerpo, dominio }) {
  const b64 = (s) => {
    const bytes = new TextEncoder().encode(s);
    let bin = "";
    for (const b of bytes) bin += String.fromCharCode(b);
    return btoa(bin);
  };
  const cabeceras = [
    `From: ${de}`,
    `To: ${para}`,
    responderA ? `Reply-To: ${responderA}` : null,
    `Subject: =?UTF-8?B?${b64(asunto)}?=`,
    `Date: ${new Date().toUTCString()}`,
    `Message-ID: <${crypto.randomUUID()}@${dominio}>`,
    "MIME-Version: 1.0",
    "Content-Type: text/plain; charset=UTF-8",
    "Content-Transfer-Encoding: base64",
  ].filter(Boolean);
  return cabeceras.join("\r\n") + "\r\n\r\n" + b64(cuerpo).replace(/.{76}/g, "$&\r\n") + "\r\n";
}
