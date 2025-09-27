import { useState } from "react";

function App() {
  const [count, setCount] = useState(0); // start at 0

  return (
    <div>
      <h1>My Counter App</h1>
      <p>Count: {count}</p>
    <button onClick={() => setCount(count + 1)}>Click Me</button>

    </div>
  );
}

export default App;
