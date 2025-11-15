const fs = require("fs");
const { FitEncoder, Message, FitConstants, FitMessages } = require("fit-encoder");

// Extend encoder with a proper RECORD message including field 253
class MyEncoder extends FitEncoder {
  constructor() {
    super();

    this.recordMessage = new Message(
      FitConstants.mesg_num.record,
      FitMessages.record,

      // These MUST be in the order of FitMessages.record, not your JSON keys
      "timestamp",          // field num 253
      "distance",
      "enhanced_altitude",
      "enhanced_speed",
      "gps_accuracy",
      "heart_rate",
      "position_lat",
      "position_long",
      "power",
      "speed",
    );
  }

  addRecord(r) {
    this.recordMessage.writeDataMessage(
      r.timestamp,              // MUST be uint32 FIT timestamp
      r.distance * 100,
      r.enhanced_altitude,
      Math.round(r.enhanced_speed * 1000),
      r.gps_accuracy,
      r.heart_rate,
      r.position_lat,
      r.position_long,
      r.power,
      Math.round(r.speed * 1000),
    );
  }
}

async function main() {
  const input = process.argv[2];
  const output = process.argv[3];

  const json = fs.readFileSync(input, "utf-8");
  const records = JSON.parse(json);

  const enc = new MyEncoder();

  for (const rec of records) {
    enc.addRecord(rec);
  }

  const bytes = enc.getFile();
  fs.writeFileSync(output, Buffer.from(bytes));

  console.log(`Wrote ${records.length} records → ${output}`);
}

main().catch(console.error);
