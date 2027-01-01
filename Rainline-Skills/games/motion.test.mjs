import test from 'node:test';
import assert from 'node:assert/strict';
import {stick, grip, strike} from './motion.mjs';

test('dead zone', () => assert.deepEqual(stick(.04, .02), [0,0]));
test('diagonal limit', () => assert.ok(Math.abs(Math.hypot(...stick(1,1))-1)<1e-10));
test('half tilt', () => assert.ok(Math.abs(stick(.55,0)[0]-.5)<1e-10));
test('handbrake keeps more lateral speed', () => assert.ok(grip(5,.1,true)>grip(5,.1)));
test('same elapsed time', () => assert.ok(Math.abs(grip(grip(5,.1),.1)-grip(5,.2))<1e-10));
test('strike window and duplicate contacts', () => {
  const resolve = strike(2,5);
  assert.deepEqual([1,2,3,4].map(t=>resolve('a',t)), ['none','hit','none','none']);
  assert.equal(resolve('b',5),'none');
});
test('blocked contact consumed', () => {
  const resolve = strike(2,5);
  assert.equal(resolve('a',2,true),'block');
  assert.equal(resolve('a',3),'none');
  assert.equal(resolve('b',3),'hit');
});
