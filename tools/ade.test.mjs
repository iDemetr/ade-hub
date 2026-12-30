import test from 'node:test'
import assert from 'node:assert/strict'
import * as fs from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { spawnSync, execFileSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'

test('independent profiles, pins, update conflicts and link protection', () => {
  const dir = fs.mkdtempSync(join(tmpdir(), 'ade-test-'))
  const repo = join(dir, 'hub')
  const project = join(dir, 'project')
  const skill = '.agents/skills/doc-gardener'
  const source = join(repo, 'skills/doc-gardener')
  const installed = join(dir, skill, 'SKILL.md')
  const cli = fileURLToPath(new URL('./ade.mjs', import.meta.url))
  const env = {
    ...process.env, HOME: dir, USERPROFILE: dir, GIT_CONFIG_NOSYSTEM: '1',
    GIT_CONFIG_COUNT: '1', GIT_CONFIG_KEY_0: 'url.' + repo.replaceAll('\\', '/') + '.insteadOf',
    GIT_CONFIG_VALUE_0: 'https://github.com/iDemetr/ade-hub.git',
    GIT_ALLOW_PROTOCOL: 'file'
  }
  const git = (...args) => execFileSync('git', args, { cwd: repo, env }).toString().trim()
  function run(expected, ...args) {
    const r = spawnSync(process.execPath, [cli, ...args], { env, encoding: 'utf8' })
    assert.equal(r.status, expected, r.stderr + r.stdout)
    return r.stderr + r.stdout
  }
  function commit(value) {
    fs.writeFileSync(join(source, 'SKILL.md'), value)
    git('add', '.')
    git('-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '-qm', value)
    return git('rev-parse', 'HEAD')
  }
  try {
    fs.mkdirSync(source, { recursive: true })
    fs.mkdirSync(project)
    fs.mkdirSync(join(repo, 'agents/doc-gardener'), { recursive: true })
    fs.writeFileSync(join(repo, 'agents/doc-gardener/doc_gardener.toml'), 'role')
    git('init', '-b', 'main')
    const pin = commit('one')
    run(0, 'install', 'role:doc-gardener')
    assert.equal(fs.readFileSync(installed, 'utf8'), 'one')
    commit('two')
    run(0, 'update', 'doc-gardener')
    assert.match(run(0, 'status'), new RegExp('role:doc-gardener ' + pin))
    assert.equal(fs.readFileSync(installed, 'utf8'), 'two')
    run(0, 'update', '--ref', pin)
    assert.equal(fs.readFileSync(installed, 'utf8'), 'one')
    fs.writeFileSync(installed, 'edited')
    assert.match(run(1, 'update'), /modified/)
    assert.equal(fs.readFileSync(installed, 'utf8'), 'edited')
    run(0, 'install', 'doc-gardener', '--project', project)
    assert.equal(fs.readFileSync(join(project, skill, 'SKILL.md'), 'utf8'), 'two')
    fs.linkSync(installed, join(dir, 'hardlink'))
    assert.match(run(1, 'update'), /Linked/)
    fs.symlinkSync(source, join(dir, 'link'), 'junction')
    assert.match(run(1, 'install', 'doc-gardener', '--project', join(dir, 'link')), /Linked/)
  } finally {
    fs.rmSync(dir, { recursive: true })
  }
})
