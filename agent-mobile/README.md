# Agent Mobile CLI

Agent Mobile CLI is a command-line tool that allows you to control real iOS and Android devices remotely using simple commands.

It is designed for:

* Teaching mobile automation
* QA engineers learning Appium concepts
* Demonstrating remote device control
* Running tests on device farms

---

## What You Can Do

* View UI elements (snapshot)
* Tap buttons by label or index
* Type text into input fields
* Swipe on screen
* Take screenshots and download locally

Example:

```bash
agent-mobile snapshot
agent-mobile tap @e3
agent-mobile type --text "hello"
agent-mobile screenshot --out shot.png
```

---

## Installation

```bash
pip install agent-mobile-cli
```

If you are in a restricted network:

```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org agent-mobile-cli
```

---

## Initial Setup

### 1. Create a profile

```bash
agent-mobile profile create lab --api http://YOUR_API_SERVER:8080
```

### 2. Use the profile

```bash
agent-mobile profile use lab
```

### 3. Select a device

```bash
agent-mobile use \
  --owner agent-1 \
  --pool gads \
  --provider gads \
  --device YOUR_DEVICE_UDID
```

### 4. Configure connection

```bash
agent-mobile connection set \
  --server-url https://YOUR-DEVICE-HUB/grid \
  --platform ios \
  --udid YOUR_DEVICE_UDID
```

Add provider-specific fields if required.

---

## Basic Usage

### View UI (Snapshot)

```bash
agent-mobile snapshot
```

Example output:

```text
@e1 app "FortiToken"
@e2 nav "FortiToken"
@e3 button "Info"
@e4 text "FortiToken"
```

---

### Tap an element

```bash
agent-mobile tap @e3
```

or:

```bash
agent-mobile tap --label "Info"
```

---

### Type text

```bash
agent-mobile type --text "hello world"
```

---

### Swipe

```bash
agent-mobile swipe --direction up
```

---

### Take screenshot

```bash
agent-mobile screenshot --out shot.png
```

This will capture a screenshot from the remote device and download it to your local machine.

---

## Check Status

### Current session

```bash
agent-mobile current
```

### List devices

```bash
agent-mobile devices
```

### System health

```bash
agent-mobile doctor
```

---

## How It Works

* CLI sends commands to a central API server
* Server assigns tasks to workers
* Workers connect to devices via Appium
* Results are returned to the CLI

You do not need to manage devices directly.

---

## Common Issues

### no reusable session exists

Make sure connection is set, or run:

```bash
agent-mobile snapshot
```

---

### Screenshot file is very small

This means the device did not return a valid image.

Check UI first:

```bash
agent-mobile snapshot
```

---

### Device not found

Run:

```bash
agent-mobile devices
```

Verify the device ID, pool, and provider.

---

## Example Workflow

```bash
agent-mobile snapshot
agent-mobile tap @e3
agent-mobile type --text "test"
agent-mobile screenshot --out result.png
```

---

## For Teaching

This tool helps demonstrate:

* UI automation concepts
* Element discovery
* Remote device control
* Distributed testing systems

Students can interact with real devices without writing code first.

---

## License

MIT License
