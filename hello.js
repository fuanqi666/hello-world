#!/usr/bin/env node
/**
 * Simple Node.js Hello World script with runtime info.
 */

const name = process.argv[2] || "World";
const isTTY = Boolean(process.stdout.isTTY);

const cyan = (s) => (isTTY ? `\x1b[36m${s}\x1b[0m` : s);
const green = (s) => (isTTY ? `\x1b[32m${s}\x1b[0m` : s);
const dim = (s) => (isTTY ? `\x1b[2m${s}\x1b[0m` : s);

console.log(green(`Hello, ${name}! 🚀`));
console.log(cyan("Welcome to your new GitHub repository."));
console.log(dim(`Running on Node.js ${process.version} (${process.platform}/${process.arch})`));
