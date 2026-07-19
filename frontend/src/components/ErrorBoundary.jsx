import React from 'react';

class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { hasError: false };
  }

  static getDerivedStateFromError(error) {
    return { hasError: true };
  }

  componentDidCatch(error, errorInfo) {
    console.error("Uncaught error:", error, errorInfo);
  }

  render() {
    if (this.state.hasError) {
      return (
        <div role="alert" className="min-h-screen bg-navy flex flex-col items-center justify-center text-white p-4">
          <div className="bg-navy-card border border-gold p-8 rounded-xl max-w-md w-full text-center shadow-lg shadow-gold/20">
            <h2 className="text-2xl font-display font-bold text-gold mb-4">Something went wrong</h2>
            <p className="mb-6 text-gray-300">We encountered an unexpected error.</p>
            <button 
              onClick={() => window.location.reload()} 
              aria-label="Reload page"
              className="bg-gold text-navy font-bold py-2 px-6 rounded hover:bg-gold-light transition-colors"
            >
              Reload Page
            </button>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}

export default ErrorBoundary;
