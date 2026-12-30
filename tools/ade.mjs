#!/usr/bin/env node
import * as fs from 'node:fs'
import { join, dirname, resolve } from 'node:path'
import { homedir } from 'node:os'
import { createHash, randomUUID } from 'node:crypto'
import { execFileSync } from 'node:child_process'
import { parseArgs } from 'node:util'

const sha = data => createHash('sha256').update(data).digest('hex')
const stat = p => fs.lstatSync(p, { throwIfNoEntry: false })
const mkdir = path => fs.mkdirSync(path, { recursive: true })
const fail = message => { throw Error(message) }
const home = homedir()
const state = join(home, '.ade')

function checkPath(path) {
  for (let p = path; dirname(p) !== p; p = dirname(p)) {
    if (stat(p)?.isSymbolicLink()) fail('Linked path: ' + p)
  }
}

function digest(path) {
  const s = stat(path)
  if (!s) return null
  if (s.isSymbolicLink() || (s.isFile() && s.nlink !== 1)) fail('Linked target: ' + path)
  if (s.isFile()) return sha(fs.readFileSync(path))
  if (!s.isDirectory()) fail('Unexpected target: ' + path)
  return sha(JSON.stringify(fs.readdirSync(path).sort().map(n => [n, digest(join(path, n))])))
}

// Read Git objects directly. No checkout, filters, submodule recursion or working files.
function snapshot(repo, ref) {
  const dir = join(state, 'cache', repo + '.git')
  checkPath(dir)
  mkdir(dir)
  const git = (...args) => execFileSync('git', ['--git-dir=' + dir, ...args],
    { maxBuffer: 8 * 1024 * 1024, windowsHide: true })
  if (!stat(join(dir, 'HEAD'))) git('init', '-q', '--bare')
  git('fetch', '-q', '--depth=1', '--no-tags', '--no-recurse-submodules',
    'https://github.com/iDemetr/' + repo + '.git', ref)
  const rev = git('rev-parse', 'FETCH_HEAD^{commit}').toString().trim()
  if (ref !== 'main' && rev !== ref) fail('Unexpected revision')
  const files = git('ls-tree', '-rz', rev).toString().split('\0').filter(Boolean).map(row => {
    const [meta, path] = row.split('\t')
    const [mode, type, id] = meta.split(' ')
    if (!path || path.split('/').some(s => !/^[\w.-]+$/.test(s) || ['.', '..', '.git'].includes(s.toLowerCase())))
      fail('Unsafe source path: ' + path)
    return { mode, type, id, path }
  })
  function copy(prefix, dest) {
    const entries = files.filter(f => f.path === prefix || f.path.startsWith(prefix + '/'))
    if (!entries.length) fail('Missing source: ' + prefix)
    for (const f of entries) {
      if (!['100644', '100755'].includes(f.mode)) fail('Unsupported source: ' + f.path)
      const target = f.path === prefix ? dest : join(dest, f.path.slice(prefix.length + 1))
      mkdir(dirname(target))
      fs.writeFileSync(target, git('cat-file', 'blob', f.id), { flag: 'wx', mode: parseInt(f.mode, 8) })
    }
  }
  return { rev, files, copy }
}

function catalog(hub, root, project) {
  const items = new Map()
  const oc = '.config/opencode/'
  for (const { path, type, id } of hub.files) {
    let m
    if ((m = /^skills\/([^/]+)\/SKILL\.md$/.exec(path))) {
      const src = 'skills/' + m[1]
      items.set(m[1], { parts: [[src, '.agents/' + src]] })
    } else if ((m = /^agents\/([^/]+)\/([^/]+\.toml)$/.exec(path))) {
      items.set('role:' + m[1], { parts: [[path, '.codex/agents/' + m[2]]] })
    } else if (!project && type === 'commit' && (m = /^plugins\/(vitals|session-trim|session-recall)$/.exec(path))) {
      const name = m[1]
      const files = name === 'vitals'
        ? ['package.json', 'index.js', 'config.js', 'metrics.js', 'render.js', 'snapshot.js', 'LICENSE']
        : ['plugins/' + name + '.js']
      const parts = name === 'vitals' ? [['', oc + path, files]] : files.map(f => [f, oc + f])
      if (name === 'session-recall') parts.unshift(['skills/session-recall', oc + 'skills/session-recall'])
      items.set('plugin:' + name, { repo: 'opencode-' + name, id, parts })
    }
  }
  for (const item of items.values()) {
    for (const part of item.parts) part[1] = join(root, part[1])
  }
  return items
}

function run() {
  const { values, positionals: [action, ...names] } = parseArgs({
    allowPositionals: true,
    options: { project: { type: 'string' }, ref: { type: 'string', default: 'main' } }
  })
  if (!['list', 'install', 'status', 'update'].includes(action))
    fail('Usage: ade list | install NAME... | status | update [NAME...] [--project DIR] [--ref SHA]')
  if (!/^(main|[a-f0-9]{40})$/.test(values.ref)) fail('Use main or a full commit SHA')
  const root = values.project ? resolve(values.project) : home
  checkPath(root)
  checkPath(state)
  if (!stat(root)?.isDirectory()) fail('Missing project directory')
  mkdir(state)
  const lock = join(state, 'busy')
  if (action !== 'status') {
    fs.mkdirSync(lock)
    process.on('exit', () => fs.rmdirSync(lock))
  }
  const receipt = join(state, sha(root) + '.json')
  checkPath(receipt)
  const installed = stat(receipt) ? JSON.parse(fs.readFileSync(receipt, 'utf8')) : {}
  if (action === 'status') {
    for (const [name, record] of Object.entries(installed)) {
      const ok = record.paths.every(([path, hash]) => {
        checkPath(path)
        return digest(path) === hash
      })
      console.log(name, record.rev, ok ? 'ok' : 'modified or missing')
      if (!ok) process.exitCode = 1
    }
    return
  }
  const hub = snapshot('ade-hub', values.ref)
  const items = catalog(hub, root, !!values.project)
  if (action === 'list') return console.log([...items.keys()].sort().join('\n'))
  if (!names.length && action === 'update') names.push(...Object.keys(installed))
  if (!names.length) fail('No items selected')
  if (names.includes('role:doc-gardener') && action === 'install' && !installed['doc-gardener']) names.push('doc-gardener')
  const plan = []
  for (const name of new Set(names)) {
    const item = items.get(name)
    if (!item) fail('Unknown item: ' + name)
    const record = installed[name]
    if (action === 'update' && !record) fail('Not installed: ' + name)
    if (record && record.paths.length !== item.parts.length) fail('Layout changed: ' + name)
    for (const [, path] of item.parts) {
      checkPath(path)
      const expected = record ? record.paths.find(([p]) => p === path)?.[1] : null
      if (expected !== digest(path)) fail('Unmanaged, modified or missing: ' + path)
    }
    if (record && record.rev !== hub.rev && action === 'install') fail('Use update for ' + name)
    if (record?.rev !== hub.rev) plan.push({ ...item, name })
  }
  if (!plan.length) return console.log('Already current', hub.rev)

  const pending = []
  const undo = []
  const transaction = join(values.project ? root : state, '.ade-' + randomUUID())
  fs.mkdirSync(transaction)
  const clean = () => {
    if (dirname(transaction) === (values.project ? root : state)) fs.rmSync(transaction, { recursive: true })
  }
  try {
    for (const { name, repo, id, parts } of plan) {
      const source = repo ? snapshot(repo, id) : hub
      const paths = []
      for (const [src, dest, files] of parts) {
        const temp = join(transaction, String(pending.length))
        if (files) for (const f of files) source.copy(f, join(temp, f))
        else source.copy(src, temp)
        const hash = digest(temp)
        paths.push([dest, hash])
        const before = installed[name]?.paths.find(([p]) => p === dest)?.[1] ?? null
        pending.push({ temp, dest, before, hash })
      }
      installed[name] = { rev: hub.rev, paths }
    }
    for (const { temp, dest, before, hash } of pending) {
      checkPath(dest)
      if (digest(dest) !== before) fail('Changed during install: ' + dest)
      if (before === hash) continue
      mkdir(dirname(dest))
      if (before) {
        fs.renameSync(dest, temp + '.old')
        undo.push(() => fs.renameSync(temp + '.old', dest))
      }
      fs.renameSync(temp, dest)
      undo.push(() => fs.renameSync(dest, temp))
    }
    const next = receipt + '.' + randomUUID()
    fs.writeFileSync(next, JSON.stringify(installed, null, 2), { flag: 'wx' })
    fs.renameSync(next, receipt)
  } catch (error) {
    for (const revert of undo.reverse()) revert()
    clean()
    throw error
  }
  clean()
  console.log(hub.rev, ...plan.map(p => p.name))
}

try { run() } catch (error) {
  console.error(error.message)
  process.exitCode = 1
}
