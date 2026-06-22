const { spawn } = require('child_process');

console.log("Starting surge...");
const child = spawn('npx.cmd', ['surge', './', 'nos-securitas-demo-1234.surge.sh'], { shell: true });

let emailSent = false;
let passwordSent = false;

child.stdout.on('data', (data) => {
  const output = data.toString();
  process.stdout.write(output);
  
  if (output.toLowerCase().includes('email:') && !emailSent) {
    emailSent = true;
    console.log("Sending email...");
    child.stdin.write('nos-securitas-demo2026@gmail.com\r\n');
  }
  if (output.toLowerCase().includes('password:') && !passwordSent) {
    passwordSent = true;
    console.log("Sending password...");
    child.stdin.write('Demo!1234\r\n');
  }
});

child.stderr.on('data', (data) => {
  console.error(`stderr: ${data}`);
});

child.on('close', (code) => {
  console.log(`child process exited with code ${code}`);
});
