const message = 'Hello from the Web container!';
async function getData() {
  const response = await fetch((process.env.API_URL || 'http://api:5000') + '/data');
  if (!response.ok) throw new Error('API unavailable');
  return response.json();
}
module.exports = { message, getData };
